"""Local token inspection. Makes no model/API requests."""
import argparse
import json
import tiktoken


def analyze(text, encoding_name='cl100k_base'):
    encoding = tiktoken.get_encoding(encoding_name)
    ids = encoding.encode(text, disallowed_special=())
    return {
        'text': text,
        'encoding': encoding_name,
        'characters': len(text),
        'tokens': len(ids),
        'token_ids': ids,
        'token_bytes_hex': [encoding.decode_single_token_bytes(i).hex() for i in ids],
        'roundtrip': encoding.decode(ids) == text,
    }


def tail_window(text, window, reserve, encoding_name='cl100k_base'):
    if window < 0 or reserve < 0 or reserve > window:
        raise ValueError('require 0 <= reserve <= window')
    encoding = tiktoken.get_encoding(encoding_name)
    ids = encoding.encode(text, disallowed_special=())
    budget = window - reserve
    kept = ids[-budget:] if budget else []
    return {
        'input_tokens': len(ids), 'input_budget': budget,
        'kept_token_count': len(kept), 'dropped_token_count': len(ids) - len(kept),
        'kept_token_ids': kept,
        'display_text': encoding.decode(kept, errors='ignore'),
        'note': 'Teaching-only tail retention. Display may omit a partial UTF-8 character. This does not model a chat service.',
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('text')
    parser.add_argument('--encoding', default='cl100k_base')
    parser.add_argument('--window', type=int)
    parser.add_argument('--reserve', type=int, default=0)
    args = parser.parse_args()
    result = (analyze(args.text, args.encoding) if args.window is None else
              tail_window(args.text, args.window, args.reserve, args.encoding))
    print(json.dumps(result, ensure_ascii=True, indent=2))


if __name__ == '__main__':
    main()
