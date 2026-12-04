#!/usr/bin/env python3
"""velquent: published Hyperliquid open-interest move reports in your terminal. Delayed, recorded events - not live data. No key, no dependencies."""
import argparse, csv, json, sys, urllib.request
FEED = 'https://velquent.com/moves/feed.json'
FIELDS = ('event_time', 'coin', 'move_pct', 'window', 'url')

def fetch():
    req = urllib.request.Request(FEED, headers={'User-Agent': 'velquent-cli/0.1'})   # the default urllib agent is refused by the CDN
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.load(r)['items']

def select(items, coin=None, min_pct=0.0, limit=10):
    rows = [i for i in items if i.get('venue') == 'DEX' and abs(i['move_pct']) >= min_pct and (not coin or i['coin'].lower() == coin.lower())]
    return sorted(rows, key=lambda i: i['event_time'], reverse=True)[:limit]

def main(argv=None):
    p = argparse.ArgumentParser(prog='velquent', description=__doc__)
    p.add_argument('--coin', help='coin symbol, e.g. BTC')
    p.add_argument('--min', type=float, default=0.0, dest='min_pct', help='minimum absolute open-interest change in percent')
    p.add_argument('--limit', type=int, default=10)
    p.add_argument('--format', choices=('table', 'json', 'csv'), default='table')
    a = p.parse_args(argv)
    try:
        rows = select(fetch(), a.coin, a.min_pct, max(0, a.limit))
    except Exception as e:
        print(f'velquent: could not read the feed ({type(e).__name__})', file=sys.stderr); return 1
    out = [{k: r[k] for k in FIELDS} for r in rows]
    if a.format == 'json':
        print(json.dumps(out, indent=2))
    elif a.format == 'csv':
        w = csv.DictWriter(sys.stdout, FIELDS); w.writeheader(); w.writerows(out)
    elif not out:
        print('No matching reports in the current feed.')
    else:
        for r in out:
            print(f"{r['event_time']}  {r['coin']:<8} OI {r['move_pct']:+6.1f}% / {r['window']}  {r['url']}")
        print('\nPublished after the event. General information, not investment advice.')
    return 0

if __name__ == '__main__':
    sys.exit(main())
