"""Week 1 project (Day3): count tokens in a text string with tiktoken.

Usage:
    python token_counter.py "some text here"
    python token_counter.py "some text here" --encoding cl100k_base
"""

import argparse
import sys
import tiktoken

sys.stdout.reconfigure(encoding="utf-8")


def count_tokens(text: str, encoding_name: str = "cl100k_base"):
    encoding = tiktoken.get_encoding(encoding_name)
    token_ids = encoding.encode(text)
    pieces = [encoding.decode([tid]) for tid in token_ids]
    return len(token_ids), pieces


def main():
    parser = argparse.ArgumentParser(description="Count tokens in a text string.")
    parser.add_argument("text", help="Text to tokenize")
    parser.add_argument(
        "--encoding",
        default="cl100k_base",
        help="tiktoken encoding name (default: cl100k_base)",
    )
    args = parser.parse_args()

    count, pieces = count_tokens(args.text, args.encoding)
    print(f"Encoding: {args.encoding}")
    print(f"Character count: {len(args.text)}")
    print(f"Token count: {count}")
    print(f"Token pieces: {pieces}")


if __name__ == "__main__":
    main()
