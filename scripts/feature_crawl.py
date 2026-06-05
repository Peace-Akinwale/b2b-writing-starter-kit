"""
Feature Crawl Tool - B2B Writing System
Targeted product/feature crawl for software companies.

What it does:
- Checks robots.txt and available sitemaps
- Pulls only relevant URLs (features, product, pricing, integrations, solutions)
- Fetches those pages and extracts headings, bullets, page summaries, and source links
- Outputs a markdown report you can reuse in comparison articles, listicles, and client KBs

Usage:
    python scripts/feature_crawl.py asana.com
    python scripts/feature_crawl.py https://clickup.com --limit 30
    python scripts/feature_crawl.py example.com --output tmp/feature-crawls/example.md
"""

import argparse
import datetime
import html
from html.parser import HTMLParser
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET


HEADERS = {
    "User-Agent": "writing-feature-crawl/1.0 (targeted product research tool)"
}
REQUEST_TIMEOUT = 20
DEFAULT_PAGE_LIMIT = 24
MAX_SITEMAP_FETCHES = 40
MAX_LIST_ITEMS = 8
MAX_PARAGRAPHS = 3

PAGE_TYPE_CONFIG = {
    "pricing": {
        "label": "Pricing",
        "score": 100,
        "keywords": {"pricing", "plans", "plan", "price"},
    },
    "feature": {
        "label": "Product / Feature",
        "score": 90,
        "keywords": {
            "feature",
            "features",
            "product",
            "products",
            "platform",
            "software",
            "workspace",
            "workflows",
        },
    },
    "integration": {
        "label": "Integration",
        "score": 80,
        "keywords": {"integration", "integrations", "apps", "app", "marketplace"},
    },
    "solution": {
        "label": "Solution / Use Case",
        "score": 55,
        "keywords": {
            "solution",
            "solutions",
            "usecase",
            "usecases",
            "use",
            "team",
            "teams",
            "industry",
        },
    },
    "docs": {
        "label": "Documentation",
        "score": 30,
        "keywords": {"docs", "doc", "help", "support", "knowledgebase"},
    },
}

NOISE_TOKENS = {
    "blog",
    "careers",
    "career",
    "jobs",
    "job",
    "webinar",
    "webinars",
    "events",
    "event",
    "podcast",
    "podcasts",
    "news",
    "press",
    "partners",
    "partner",
    "about",
    "company",
    "legal",
    "privacy",
    "terms",
    "security",
    "contact",
    "customers",
    "customer",
    "case-study",
    "case-studies",
    "case",
    "stories",
    "story",
    "template",
    "templates",
    "academy",
    "community",
    "forum",
    "status",
    "login",
    "signin",
    "sign-in",
    "signup",
    "sign-up",
    "register",
    "lp",
    "ebook",
    "ebooks",
    "guide",
    "guides",
    "glossary",
    "compare",
    "comparison",
    "vs",
}

GENERIC_LABELS = {
    "features",
    "feature",
    "pricing",
    "integrations",
    "integration",
    "solutions",
    "solution",
    "products",
    "product",
    "platform",
    "overview",
    "software",
}

FEATURE_PHRASE_BLOCKLIST = {
    "book a demo",
    "contact sales",
    "get started",
    "learn more",
    "request a demo",
    "start free",
    "start for free",
    "sign up",
    "try for free",
    "watch demo",
    "watch video",
    "see pricing",
    "view all",
    "powered by",
    "trusted by",
    "compare plans",
}

FALLBACK_SITEMAP_PATHS = [
    "/sitemap.xml",
    "/sitemap_index.xml",
    "/sitemap-index.xml",
    "/sitemaps.xml",
]


def normalize_domain(raw_value):
    value = raw_value.strip()
    if not value:
        raise ValueError("Domain is required.")

    if not re.match(r"^https?://", value, re.IGNORECASE):
        value = "https://" + value

    parsed = urllib.parse.urlparse(value)
    host = parsed.netloc or parsed.path
    host = host.strip("/").lower()

    if host.startswith("www."):
        host = host[4:]

    if not host:
        raise ValueError("Could not determine domain.")

    return host


def host_variants(domain):
    variants = [domain]
    if not domain.startswith("www."):
        variants.append("www." + domain)
    return variants


def same_site(host, root_domain):
    host = host.lower()
    if host.startswith("www."):
        host = host[4:]
    return host == root_domain or host.endswith("." + root_domain)


def request_text(url):
    request = urllib.request.Request(url, headers=HEADERS)

    try:
        with urllib.request.urlopen(request, timeout=REQUEST_TIMEOUT) as response:
            raw = response.read()
            charset = response.headers.get_content_charset() or "utf-8"
            try:
                text = raw.decode(charset, errors="replace")
            except LookupError:
                text = raw.decode("utf-8", errors="replace")
            return {
                "url": response.geturl(),
                "content_type": response.headers.get("Content-Type", ""),
                "text": text,
            }
    except (urllib.error.HTTPError, urllib.error.URLError, TimeoutError):
        return None


def fetch_first(urls):
    for url in urls:
        result = request_text(url)
        if result:
            return result
    return None


def parse_robots(domain):
    candidates = []
    for host in host_variants(domain):
        candidates.append("https://{0}/robots.txt".format(host))
        candidates.append("http://{0}/robots.txt".format(host))

    response = fetch_first(candidates)
    if not response:
        return {"url": None, "sitemaps": [], "disallows": []}

    sitemaps = []
    disallows = []

    for line in response["text"].splitlines():
        cleaned = line.strip()
        if not cleaned or cleaned.startswith("#"):
            continue

        lower = cleaned.lower()
        if lower.startswith("sitemap:"):
            sitemap = cleaned.split(":", 1)[1].strip()
            if sitemap:
                sitemaps.append(sitemap)
        elif lower.startswith("disallow:"):
            path = cleaned.split(":", 1)[1].strip()
            if path:
                disallows.append(path)

    return {
        "url": response["url"],
        "sitemaps": dedupe(sitemaps),
        "disallows": disallows,
    }


def parse_xml_sitemap(xml_text):
    try:
        root = ET.fromstring(xml_text)
    except ET.ParseError:
        return None, []

    local_name = root.tag.split("}")[-1].lower()
    locations = []

    for node in root.findall(".//{*}loc"):
        if node.text and node.text.strip():
            locations.append(node.text.strip())

    return local_name, locations


def collect_sitemap_urls(domain, seed_sitemaps):
    sitemap_queue = list(seed_sitemaps)
    if not sitemap_queue:
        for host in host_variants(domain):
            for path in FALLBACK_SITEMAP_PATHS:
                sitemap_queue.append("https://{0}{1}".format(host, path))

    fetched_sitemaps = []
    discovered_urls = []
    seen_sitemaps = set()

    while sitemap_queue and len(fetched_sitemaps) < MAX_SITEMAP_FETCHES:
        sitemap_url = sitemap_queue.pop(0)
        if sitemap_url in seen_sitemaps:
            continue

        seen_sitemaps.add(sitemap_url)
        response = request_text(sitemap_url)
        if not response:
            continue

        xml_kind, locations = parse_xml_sitemap(response["text"])
        if not xml_kind:
            continue

        fetched_sitemaps.append(response["url"])

        if xml_kind == "sitemapindex":
            for location in locations:
                if location not in seen_sitemaps:
                    sitemap_queue.append(location)
        elif xml_kind == "urlset":
            for location in locations:
                parsed = urllib.parse.urlparse(location)
                if parsed.netloc and same_site(parsed.netloc, domain):
                    discovered_urls.append(location)

    return dedupe(fetched_sitemaps), dedupe(discovered_urls)


def canonical_url(url):
    parsed = urllib.parse.urlparse(url)
    host = parsed.netloc.lower()
    if host.startswith("www."):
        host = host[4:]

    path = parsed.path or "/"
    path = re.sub(r"/{2,}", "/", path)
    if path != "/" and path.endswith("/"):
        path = path[:-1]

    return urllib.parse.urlunparse(("https", host, path, "", "", ""))


def path_tokens(url):
    parsed = urllib.parse.urlparse(url)
    tokens = []

    host = parsed.netloc.lower()
    if host.startswith("www."):
        host = host[4:]

    host_prefix = host.split(".")[0]
    if host_prefix in {"help", "docs", "support"}:
        tokens.append(host_prefix)

    for part in re.split(r"[/._-]+", parsed.path.lower()):
        if part:
            tokens.append(part)

    return tokens


def classify_url(url):
    parsed = urllib.parse.urlparse(url)
    path = parsed.path.lower()
    tokens = path_tokens(url)

    if not parsed.netloc:
        return None

    if path.endswith(".xml") or path.endswith(".pdf") or path.endswith(".jpg") or path.endswith(".png"):
        return None

    if any(token in NOISE_TOKENS for token in tokens):
        return None

    if path.count("/") > 6:
        return None

    page_type = "other"
    score = 5 if path == "/" else 0

    for candidate_type, config in PAGE_TYPE_CONFIG.items():
        if set(tokens).intersection(config["keywords"]):
            if config["score"] > score:
                score = config["score"]
                page_type = candidate_type

    if parsed.netloc.lower().startswith(("help.", "docs.", "support.")):
        if score < PAGE_TYPE_CONFIG["docs"]["score"]:
            score = PAGE_TYPE_CONFIG["docs"]["score"]
            page_type = "docs"

    if page_type == "other":
        if len(tokens) <= 2:
            score = 15
        else:
            return None

    if len(tokens) <= 3:
        score += 10

    if parsed.path.count("/") <= 2:
        score += 5

    return {
        "url": canonical_url(url),
        "page_type": page_type,
        "score": score,
    }


def dedupe(values):
    seen = set()
    output = []
    for value in values:
        if value in seen:
            continue
        seen.add(value)
        output.append(value)
    return output


def clean_text(value):
    return re.sub(r"\s+", " ", html.unescape(value)).strip()


class PageParser(HTMLParser):
    def __init__(self):
        HTMLParser.__init__(self)
        self.title = ""
        self.meta_description = ""
        self.headings = {"h1": [], "h2": [], "h3": []}
        self.list_items = []
        self.paragraphs = []
        self.links = []
        self._open_blocks = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        tag = tag.lower()

        if tag == "meta":
            name = attrs.get("name", "").lower()
            if name == "description" and attrs.get("content"):
                self.meta_description = clean_text(attrs["content"])

        if tag in {"title", "h1", "h2", "h3", "li", "p"}:
            self._open_blocks.append({"tag": tag, "chunks": []})
        elif tag == "a":
            self._open_blocks.append(
                {"tag": "a", "chunks": [], "href": attrs.get("href", "").strip()}
            )

    def handle_data(self, data):
        text = clean_text(data)
        if not text:
            return

        for block in self._open_blocks:
            block["chunks"].append(text)

    def handle_endtag(self, tag):
        tag = tag.lower()

        for index in range(len(self._open_blocks) - 1, -1, -1):
            block = self._open_blocks[index]
            if block["tag"] != tag:
                continue

            text = clean_text(" ".join(block["chunks"]))
            self._open_blocks.pop(index)

            if not text:
                return

            if tag == "title":
                if not self.title:
                    self.title = text
            elif tag in {"h1", "h2", "h3"}:
                self.headings[tag].append(text)
            elif tag == "li":
                self.list_items.append(text)
            elif tag == "p":
                self.paragraphs.append(text)
            elif tag == "a" and block.get("href"):
                self.links.append({"text": text, "href": block["href"]})
            return


def split_title(title):
    if not title:
        return ""

    for separator in (" | ", " - ", " – ", " — ", ": "):
        if separator in title:
            return title.split(separator, 1)[0].strip()
    return title.strip()


def title_from_slug(url):
    parsed = urllib.parse.urlparse(url)
    slug = parsed.path.strip("/").split("/")[-1]
    if not slug:
        return ""
    return slug.replace("-", " ").replace("_", " ").strip().title()


def pick_page_label(page):
    candidates = []

    if page["headings"]["h1"]:
        candidates.append(page["headings"]["h1"][0])

    if page["title"]:
        candidates.append(split_title(page["title"]))

    candidates.append(title_from_slug(page["url"]))

    for candidate in candidates:
        cleaned = clean_text(candidate)
        if not cleaned:
            continue
        return cleaned

    return page["url"]


def normalize_inventory_label(text):
    cleaned = clean_text(text)
    cleaned = re.sub(r"\s+[|:-]\s+.*$", "", cleaned).strip()
    cleaned = cleaned.strip(".,:;")

    if not cleaned:
        return None

    lowered = cleaned.lower()

    if lowered in GENERIC_LABELS:
        return None

    if any(phrase in lowered for phrase in FEATURE_PHRASE_BLOCKLIST):
        return None

    if len(cleaned.split()) > 10:
        return None

    if lowered.startswith(("how ", "why ", "what ", "when ", "where ")):
        return None

    if re.search(r"[.!?]$", cleaned):
        return None

    return cleaned


def summarise_page(url, page_type, response_text, root_domain):
    parser = PageParser()
    parser.feed(response_text)

    title = clean_text(parser.title)
    meta_description = clean_text(parser.meta_description)
    headings = {
        "h1": dedupe(parser.headings["h1"])[:2],
        "h2": dedupe(parser.headings["h2"])[:8],
        "h3": dedupe(parser.headings["h3"])[:8],
    }

    list_items = []
    for item in dedupe(parser.list_items):
        if 2 <= len(item.split()) <= 18:
            list_items.append(item)
    list_items = list_items[: MAX_LIST_ITEMS * 2]

    paragraphs = []
    for paragraph in dedupe(parser.paragraphs):
        if len(paragraph.split()) >= 8:
            paragraphs.append(paragraph)
    paragraphs = paragraphs[:MAX_PARAGRAPHS]

    relevant_links = []
    seen_links = set()
    for link in parser.links:
        href = link.get("href")
        if not href:
            continue
        if href.startswith("#") or href.startswith("mailto:") or href.startswith("tel:"):
            continue

        resolved = canonical_url(urllib.parse.urljoin(url, href))
        parsed = urllib.parse.urlparse(resolved)
        if not same_site(parsed.netloc, root_domain):
            continue

        classification = classify_url(resolved)
        if not classification:
            continue

        key = classification["url"]
        if key in seen_links:
            continue

        seen_links.add(key)
        relevant_links.append(
            {
                "url": key,
                "text": clean_text(link.get("text", "")),
                "page_type": classification["page_type"],
                "score": classification["score"],
            }
        )

    relevant_links.sort(key=lambda item: (-item["score"], item["url"]))

    return {
        "url": url,
        "page_type": page_type,
        "title": title,
        "meta_description": meta_description,
        "headings": headings,
        "list_items": list_items,
        "paragraphs": paragraphs,
        "relevant_links": relevant_links,
        "label": pick_page_label(
            {
                "url": url,
                "title": title,
                "headings": headings,
            }
        ),
    }


def add_candidate(candidate_map, url):
    classification = classify_url(url)
    if not classification:
        return

    key = classification["url"]
    existing = candidate_map.get(key)
    if not existing or classification["score"] > existing["score"]:
        candidate_map[key] = classification


def collect_pages(domain, discovered_urls, page_limit):
    candidate_map = {}

    homepage = "https://{0}/".format(domain)
    add_candidate(candidate_map, homepage)

    for url in discovered_urls:
        add_candidate(candidate_map, url)

    fetched_pages = []
    fetched_urls = set()

    while len(fetched_pages) < page_limit:
        remaining = [
            item
            for item in candidate_map.values()
            if item["url"] not in fetched_urls
        ]
        if not remaining:
            break

        remaining.sort(
            key=lambda item: (
                -item["score"],
                item["page_type"] != "pricing",
                item["url"],
            )
        )

        next_candidate = remaining[0]
        fetched_urls.add(next_candidate["url"])
        response = request_text(next_candidate["url"])
        if not response or "text/html" not in response["content_type"]:
            continue

        page = summarise_page(
            response["url"],
            next_candidate["page_type"],
            response["text"],
            domain,
        )
        fetched_pages.append(page)

        for link in page["relevant_links"]:
            add_candidate(candidate_map, link["url"])

    fetched_pages.sort(
        key=lambda page: (
            page["page_type"] != "pricing",
            page["page_type"] != "feature",
            page["page_type"] != "integration",
            page["url"],
        )
    )

    return fetched_pages, list(candidate_map.values())


def update_inventory(inventory, label, category, source_url, evidence):
    normalized = normalize_inventory_label(label)
    if not normalized:
        return

    key = normalized.lower()
    if key not in inventory:
        inventory[key] = {
            "label": normalized,
            "category": category,
            "sources": [],
            "evidence": [],
        }

    if source_url not in inventory[key]["sources"]:
        inventory[key]["sources"].append(source_url)

    cleaned_evidence = clean_text(evidence)
    if cleaned_evidence and cleaned_evidence not in inventory[key]["evidence"]:
        inventory[key]["evidence"].append(cleaned_evidence)


def build_inventory(pages):
    inventory = {}

    for page in pages:
        if page["page_type"] in {"feature", "integration", "solution"}:
            update_inventory(
                inventory,
                page["label"],
                page["page_type"],
                page["url"],
                page["title"] or page["label"],
            )

        short_candidates = []
        short_candidates.extend(page["headings"]["h2"][:8])
        short_candidates.extend(page["headings"]["h3"][:8])
        short_candidates.extend(page["list_items"][:12])

        for candidate in short_candidates:
            normalized = normalize_inventory_label(candidate)
            if not normalized:
                continue

            word_count = len(normalized.split())
            if word_count > 7:
                continue

            update_inventory(
                inventory,
                normalized,
                page["page_type"],
                page["url"],
                candidate,
            )

        for link in page["relevant_links"]:
            link_text = normalize_inventory_label(link["text"])
            if not link_text:
                continue

            if len(link_text.split()) > 6:
                continue

            update_inventory(
                inventory,
                link_text,
                link["page_type"],
                link["url"],
                "Discovered via internal link on {0}".format(page["url"]),
            )

    inventory_items = list(inventory.values())
    inventory_items.sort(
        key=lambda item: (
            item["category"] != "feature",
            item["category"] != "integration",
            item["category"] != "pricing",
            item["label"].lower(),
        )
    )
    return inventory_items


def render_page_summary(page):
    lines = []
    page_heading = "[{0}]({1})".format(page["label"], page["url"])
    lines.append("#### {0}".format(page_heading))

    if page["title"] and page["title"] != page["label"]:
        lines.append("- Page title: {0}".format(page["title"]))

    if page["headings"]["h1"]:
        lines.append("- H1: {0}".format(page["headings"]["h1"][0]))

    if page["meta_description"]:
        lines.append("- Meta description: {0}".format(page["meta_description"]))

    if page["paragraphs"]:
        lines.append("- Summary:")
        for paragraph in page["paragraphs"]:
            lines.append("  - {0}".format(paragraph))

    if page["headings"]["h2"]:
        lines.append("- Key headings:")
        for heading in page["headings"]["h2"][:MAX_LIST_ITEMS]:
            lines.append("  - {0}".format(heading))

    if page["list_items"]:
        lines.append("- Key bullets:")
        for item in page["list_items"][:MAX_LIST_ITEMS]:
            lines.append("  - {0}".format(item))

    if page["relevant_links"]:
        lines.append("- Relevant internal links:")
        for link in page["relevant_links"][:MAX_LIST_ITEMS]:
            if link["text"]:
                lines.append("  - [{0}]({1})".format(link["text"], link["url"]))
            else:
                lines.append("  - {0}".format(link["url"]))

    return "\n".join(lines)


def render_inventory_section(inventory_items):
    grouped = {
        "feature": [],
        "integration": [],
        "pricing": [],
        "solution": [],
        "docs": [],
        "other": [],
    }

    for item in inventory_items:
        grouped.setdefault(item["category"], []).append(item)

    section_titles = [
        ("feature", "Core Products / Features"),
        ("integration", "Integrations"),
        ("pricing", "Pricing / Plan Mentions"),
        ("solution", "Solutions / Use Cases"),
        ("docs", "Documentation Signals"),
        ("other", "Other Product Signals"),
    ]

    lines = ["## Feature Inventory"]

    for key, title in section_titles:
        items = grouped.get(key) or []
        if not items:
            continue

        lines.append("")
        lines.append("### {0}".format(title))
        for item in items:
            lines.append("- **{0}**".format(item["label"]))
            source_links = ", ".join(
                "[source]({0})".format(source_url) for source_url in item["sources"][:4]
            )
            if source_links:
                lines.append("  - Sources: {0}".format(source_links))
            if item["evidence"]:
                lines.append(
                    "  - Evidence: {0}".format("; ".join(item["evidence"][:3]))
                )

    return "\n".join(lines)


def render_report(domain, robots, sitemap_urls, discovered_urls, pages, inventory_items):
    created_at = datetime.datetime.utcnow().strftime("%Y-%m-%d %H:%M UTC")
    page_groups = {
        "pricing": [],
        "feature": [],
        "integration": [],
        "solution": [],
        "docs": [],
        "other": [],
    }

    for page in pages:
        page_groups.setdefault(page["page_type"], []).append(page)

    lines = [
        "# Feature Crawl: {0}".format(domain),
        "",
        "- Crawled: {0}".format(created_at),
        "- Robots.txt: {0}".format(robots["url"] or "Not found"),
        "- Sitemaps used: {0}".format(len(sitemap_urls)),
        "- Relevant URLs discovered: {0}".format(len(discovered_urls)),
        "- Pages fetched: {0}".format(len(pages)),
    ]

    if sitemap_urls:
        lines.append("")
        lines.append("## Sitemap Sources")
        for sitemap_url in sitemap_urls:
            lines.append("- {0}".format(sitemap_url))

    if robots["disallows"]:
        lines.append("")
        lines.append("## Robots Notes")
        for path in robots["disallows"][:10]:
            lines.append("- Disallow: {0}".format(path))

    lines.append("")
    lines.append("## Priority Source Pages")

    ordered_sections = [
        ("pricing", "Pricing"),
        ("feature", "Product / Feature Pages"),
        ("integration", "Integration Pages"),
        ("solution", "Solution / Use Case Pages"),
        ("docs", "Documentation Pages"),
        ("other", "Other Useful Pages"),
    ]

    for key, title in ordered_sections:
        items = page_groups.get(key) or []
        if not items:
            continue
        lines.append("")
        lines.append("### {0}".format(title))
        for page in items:
            lines.append(render_page_summary(page))
            lines.append("")

    lines.append(render_inventory_section(inventory_items))
    lines.append("")
    lines.append("## How to Use This")
    lines.append(
        "- Use the page summaries above to understand how the company frames its product, pricing, and integrations."
    )
    lines.append(
        "- Use the feature inventory as a coverage checklist before writing comparison articles or listicles."
    )
    lines.append(
        "- Verify any important claim by opening the linked source pages rather than relying on memory."
    )

    return "\n".join(lines).strip() + "\n"


def safe_output_path(domain, explicit_output):
    if explicit_output:
        output_path = explicit_output
    else:
        repo_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        output_dir = os.path.join(repo_root, "tmp", "feature-crawls")
        output_path = os.path.join(output_dir, "{0}.md".format(domain))

    parent_dir = os.path.dirname(output_path)
    if parent_dir and not os.path.exists(parent_dir):
        os.makedirs(parent_dir)

    return output_path


def parse_args():
    parser = argparse.ArgumentParser(description="Targeted product feature crawl")
    parser.add_argument("domain", help="Domain to crawl, for example asana.com")
    parser.add_argument(
        "--limit",
        type=int,
        default=DEFAULT_PAGE_LIMIT,
        help="Maximum number of pages to fetch",
    )
    parser.add_argument(
        "--output",
        help="Optional output markdown path. Defaults to tmp/feature-crawls/[domain].md",
    )
    return parser.parse_args()


def main():
    args = parse_args()

    try:
        domain = normalize_domain(args.domain)
    except ValueError as error:
        print(str(error))
        sys.exit(1)

    robots = parse_robots(domain)
    sitemap_urls, discovered_urls = collect_sitemap_urls(domain, robots["sitemaps"])
    pages, candidate_urls = collect_pages(domain, discovered_urls, max(4, args.limit))
    inventory_items = build_inventory(pages)
    report = render_report(
        domain,
        robots,
        sitemap_urls,
        discovered_urls or [item["url"] for item in candidate_urls],
        pages,
        inventory_items,
    )

    output_path = safe_output_path(domain, args.output)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(report)

    print("Feature crawl complete for {0}".format(domain))
    print("Saved to {0}".format(output_path))


if __name__ == "__main__":
    main()
