import sys, argparse
from urllib.parse import quote, unquote, urlencode, parse_qs

def main():
    p = argparse.ArgumentParser(description="URL encode/decode")
    sub = p.add_subparsers(dest="cmd")
    sub.add_parser("encode").add_argument("text", nargs="?")
    sub.add_parser("decode").add_argument("text", nargs="?")
    q = sub.add_parser("query")
    q.add_argument("params", nargs="+", help="key=value pairs")
    sub.add_parser("parse").add_argument("url", nargs="?")
    args = p.parse_args()
    if args.cmd == "encode":
        text = args.text or sys.stdin.read().strip()
        print(quote(text, safe=""))
    elif args.cmd == "decode":
        text = args.text or sys.stdin.read().strip()
        print(unquote(text))
    elif args.cmd == "query":
        pairs = dict(kv.split("=", 1) for kv in args.params)
        print(urlencode(pairs))
    elif args.cmd == "parse":
        text = args.url or sys.stdin.read().strip()
        if "?" in text: text = text.split("?", 1)[1]
        for k, v in parse_qs(text).items():
            print(f"{k} = {v[0] if len(v)==1 else v}")
    else:
        p.print_help()

if __name__ == "__main__":
    main()
