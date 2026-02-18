#!/usr/bin/env python3
"""
Simple SVG optimizer (no Node required).

Usage:
  python3 optimize_svg.py input.svg output.svg [--strip-metadata] [--strip-ids] [--precision N]

What it does:
- Removes XML/HTML comments
- Collapses whitespace
- Removes redundant spaces between tags
- Optionally strips <metadata>, <title>, <desc>
- Optionally strips id="" attributes (ONLY if you don't reference them with CSS/JS)
- Optionally rounds floats to N decimals (default 3)

This won't be as aggressive as SVGO, but it's safe and effective for large blueprint-like SVGs.
"""
import argparse, re, sys

def strip_comments(s: str) -> str:
    return re.sub(r'<!--.*?-->', '', s, flags=re.S)

def strip_metadata(s: str) -> str:
    s = re.sub(r'<metadata\b.*?</metadata>', '', s, flags=re.S|re.I)
    s = re.sub(r'<title\b.*?</title>', '', s, flags=re.S|re.I)
    s = re.sub(r'<desc\b.*?</desc>', '', s, flags=re.S|re.I)
    return s

def strip_ids(s: str) -> str:
    # Warning: Only safe if you don't rely on ids for styling/links.
    s = re.sub(r'\s+id="[^"]*"', '', s)
    s = re.sub(r"\s+id='[^']*'", '', s)
    return s

def round_floats(s: str, n: int) -> str:
    # Round numbers like 123.456789 -> 123.457
    def repl(m):
        val = m.group(0)
        if '.' not in val:
            return val
        try:
            f = float(val)
        except ValueError:
            return val
        fmt = f"{{:.{n}f}}".format(f)
        # Remove trailing zeros
        fmt = fmt.rstrip('0').rstrip('.')
        return fmt
    # Avoid matching hex colors etc; match standalone floats/ints
    return re.sub(r'(?<![A-Za-z#])[-+]?\d*\.\d+|(?<![A-Za-z#])[-+]?\d+(?![A-Za-z])', repl, s)

def collapse_whitespace(s: str) -> str:
    s = re.sub(r'\s+', ' ', s)
    s = re.sub(r'>\s+<', '><', s)
    s = re.sub(r'\s+/>', '/>', s)
    s = re.sub(r'\s+>', '>', s)
    return s.strip()

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('input')
    ap.add_argument('output')
    ap.add_argument('--strip-metadata', action='store_true')
    ap.add_argument('--strip-ids', action='store_true')
    ap.add_argument('--precision', type=int, default=3)
    args = ap.parse_args()

    with open(args.input, 'r', encoding='utf-8', errors='ignore') as f:
        s = f.read()

    s = strip_comments(s)
    if args.strip_metadata:
        s = strip_metadata(s)
    if args.strip_ids:
        s = strip_ids(s)
    if args.precision is not None:
        s = round_floats(s, args.precision)
    s = collapse_whitespace(s)

    with open(args.output, 'w', encoding='utf-8') as f:
        f.write(s)

    before = len(open(args.input,'rb').read())
    after = len(open(args.output,'rb').read())
    ratio = (1 - (after / max(before,1))) * 100
    print(f"Saved {args.output}")
    print(f"Size: {before/1024:.1f} KB -> {after/1024:.1f} KB  ({ratio:.1f}% smaller)")

if __name__ == '__main__':
    main()
