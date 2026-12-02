#!/usr/bin/env python3
"""Discover popular Instagram reels and save their available videos."""
import argparse
import json
import os
import re
import sys
from decimal import Decimal, InvalidOperation
from pathlib import Path

import requests
from apify_client import ApifyClient


def available_run_budget(token):
    """Fail closed if current account usage cannot be verified."""
    try:
        response = requests.get('https://api.apify.com/v2/users/me/usage/monthly',
                                headers={'Authorization': f'Bearer {token}'}, timeout=15)
        response.raise_for_status()
        amount = response.json()['data']['totalUsageCreditsUsdAfterVolumeDiscount']
        usage = Decimal(str(amount))
        if not usage.is_finite() or usage < 0:
            raise ValueError('invalid usage amount')
    except (requests.RequestException, ValueError, KeyError, TypeError, InvalidOperation) as exc:
        sys.exit(f'Cannot verify Apify monthly usage; search not started: {exc}')
    remaining = Decimal('4.50') - usage
    if remaining <= 0:
        sys.exit(f'Apify monthly usage is ${usage:.4f}; $4.50 limit reached. Search not started.')
    print(f'Apify monthly usage: ${usage:.4f}; stopping threshold: $4.50.')
    # Limit individual paid runs as well as reserving a $0.50 margin below $5.
    return min(remaining, Decimal('0.10'))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--keywords', default='health, wellness, nutrition, fitness', help='Comma-separated search terms')
    parser.add_argument('--limit', type=int, default=10, help='Maximum results per term (1–250)')
    parser.add_argument('--output', type=Path, default=Path('Downloaded Reels'))
    args = parser.parse_args()
    if not 1 <= args.limit <= 250:
        parser.error('--limit must be between 1 and 250')
    token = os.environ.get('APIFY_TOKEN')
    if not token:
        sys.exit('Set the APIFY_TOKEN environment variable first.')
    client = ApifyClient(token)
    budget = available_run_budget(token)
    run = client.actor('apify/instagram-search-scraper').call(run_input={
        'search': args.keywords, 'searchType': 'popular', 'searchLimit': args.limit,
    }, max_total_charge_usd=budget)
    if not run or getattr(run, 'status', None) != 'SUCCEEDED':
        sys.exit(f"Apify run did not succeed: {run.get('status') if run else 'no result'}")
    args.output.mkdir(parents=True, exist_ok=True)
    items = list(client.dataset(run['defaultDatasetId']).iterate_items())
    (args.output / 'results.json').write_text(json.dumps(items, indent=2, ensure_ascii=False), encoding='utf-8')
    seen = set()
    report = []
    for item in items:
        if item.get('error'):
            print(f"Search returned {item['error']}: {item.get('inputUrl', '')}")
            continue
        code = re.sub(r'[^A-Za-z0-9_-]', '', str(item.get('shortCode') or item.get('id') or ''))
        url = item.get('videoUrl')
        if not code or not url or code in seen:
            continue
        seen.add(code)
        target = args.output / f'{code}.mp4'
        if target.exists():
            print(f'Skipping existing {target}')
            report.append((target.name, item))
            continue
        temp = target.with_suffix('.part')
        try:
            with requests.get(url, stream=True, timeout=(15, 120)) as response:
                response.raise_for_status()
                with temp.open('wb') as file:
                    for chunk in response.iter_content(chunk_size=1024 * 1024):
                        file.write(chunk)
            temp.replace(target)
            report.append((target.name, item))
            print(f'Saved {target}')
        except requests.RequestException as exc:
            temp.unlink(missing_ok=True)
            print(f'Could not download {code}: {exc}', file=sys.stderr)
    lines = ['Counts reported by Apify at search time. Missing counts are unavailable.', '']
    for name, item in report:
        views = item.get('videoViewCount')
        plays = item.get('videoPlayCount')
        lines.extend([f'File: {name}', f'Creator: {item.get("ownerUsername") or "Unknown"}',
                      f'Views: {views if views is not None else "Unavailable"}',
                      f'Plays: {plays if plays is not None else "Unavailable"}',
                      f'URL: {item.get("url") or "Unavailable"}', ''])
    (args.output / 'view-counts.txt').write_text('\n'.join(lines), encoding='utf-8')
    print(f'Saved {len(items)} result records to {args.output / "results.json"}')


if __name__ == '__main__':
    main()
