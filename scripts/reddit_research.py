"""
Reddit Research Tool — B2B Writing System
Fetches top posts + comments from specified subreddits on a topic.
No API key needed. Uses Reddit's public JSON endpoints.

Usage:
    python scripts/reddit_research.py "keyword" "subreddit1,subreddit2"

Example:
    python scripts/reddit_research.py "PPC management" "PPC,SEO,bigseo"
    python scripts/reddit_research.py "client portal" "SaaS,Entrepreneur,freelance"
"""

import urllib.request
import urllib.parse
import json
import sys
import time

HEADERS = {'User-Agent': 'writing-research/1.0 (personal research tool)'}


def fetch_json(url):
    req = urllib.request.Request(url, headers=HEADERS)
    try:
        with urllib.request.urlopen(req, timeout=10) as response:
            return json.loads(response.read())
    except Exception as e:
        print(f"  [error] {e}")
        return None


def get_top_comments(permalink, limit=5):
    url = f'https://www.reddit.com{permalink}.json?limit={limit}&sort=top'
    data = fetch_json(url)
    if not data or len(data) < 2:
        return []
    comments = []
    for item in data[1]['data']['children'][:limit]:
        if item['kind'] == 't1':
            body = item['data'].get('body', '').strip()
            score = item['data'].get('score', 0)
            # Only keep substantive comments (not one-liners, not downvoted)
            if len(body) > 60 and score > 1:
                comments.append({'body': body[:500], 'score': score})
    return comments


def search_subreddit(keyword, subreddit, limit=5):
    url = (
        f'https://www.reddit.com/r/{subreddit}/search.json'
        f'?q={urllib.parse.quote(keyword)}'
        f'&sort=top&limit={limit}&restrict_sr=1&t=year'
    )
    data = fetch_json(url)
    if not data:
        return []
    results = []
    for post in data['data']['children']:
        p = post['data']
        results.append({
            'subreddit': subreddit,
            'title': p['title'],
            'score': p['score'],
            'url': f"https://reddit.com{p['permalink']}",
            'selftext': p.get('selftext', '').strip()[:400],
            'permalink': p['permalink'],
            'comments': []
        })
    return results


def main():
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(1)

    keyword = sys.argv[1]
    subreddits = [s.strip() for s in sys.argv[2].split(',')]

    print(f"\n{'=' * 60}")
    print(f"REDDIT RESEARCH: \"{keyword}\"")
    print(f"Subreddits: {', '.join(f'r/{s}' for s in subreddits)}")
    print(f"{'=' * 60}\n")

    all_results = []

    for subreddit in subreddits:
        print(f"Fetching r/{subreddit}...")
        posts = search_subreddit(keyword, subreddit)
        for post in posts:
            time.sleep(1.5)  # respect rate limits
            post['comments'] = get_top_comments(post['permalink'])
        all_results.extend(posts)
        time.sleep(2)

    # Sort by score across all subreddits
    all_results.sort(key=lambda x: x['score'], reverse=True)

    print(f"\n{'=' * 60}")
    print("RESULTS — TOP POSTS + READER LANGUAGE")
    print(f"{'=' * 60}\n")

    for r in all_results[:12]:
        print(f"[r/{r['subreddit']}] {r['title']}")
        print(f"Score: {r['score']}  |  {r['url']}")

        if r['selftext']:
            print(f"\nPost text:\n{r['selftext']}")

        if r['comments']:
            print(f"\nTop comments:")
            for c in sorted(r['comments'], key=lambda x: x['score'], reverse=True):
                print(f"\n  [{c['score']} pts] {c['body']}")

        print(f"\n{'-' * 40}\n")

    print(f"\n{'=' * 60}")
    print("EXTRACTION GUIDE")
    print(f"{'=' * 60}")
    print("""
From the above, extract for your research notes:

PAIN POINT PHRASES
  — Exact words people use to describe frustration
  — "I keep having to...", "nobody tells you...", "the thing is..."

QUESTIONS THEY'RE ACTUALLY ASKING
  — Not the polished SEO version — the real one

VOCABULARY
  — Terms, abbreviations, and framings practitioners use with each other

CONTRARIAN TAKES
  — Strong opinions or pushback worth referencing or challenging

SPECIFIC NUMBERS / SITUATIONS
  — "$X and it still can't..." type specifics — gold for intros
""")


if __name__ == '__main__':
    main()
