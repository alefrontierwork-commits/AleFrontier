"""Week 1 project (Day3-2): compare English vs Korean tokenization with tiktoken."""

import sys
import tiktoken

sys.stdout.reconfigure(encoding="utf-8")


def describe(text: str, encoding_name: str = "cl100k_base"):
    encoding = tiktoken.get_encoding(encoding_name)
    token_ids = encoding.encode(text)

    pieces = []
    for tid in token_ids:
        raw_bytes = encoding.decode_single_token_bytes(tid)
        try:
            pieces.append(raw_bytes.decode("utf-8"))
        except UnicodeDecodeError:
            # This token is only part of a multi-byte UTF-8 character
            # (this happens often with Korean), so it cannot be decoded
            # on its own -- show the raw bytes instead.
            pieces.append(f"<{raw_bytes.hex()}>")

    print(f"Text: {text!r}")
    print(f"Character count: {len(text)}")
    print(f"Token count: {len(token_ids)}")
    print(f"Chars per token: {len(text) / len(token_ids):.2f}")
    print(f"Token pieces: {pieces}")
    print()


if __name__ == "__main__":
    describe("Hello, how are you today?")
    describe("안녕하세요, 오늘 기분이 어때요?")
