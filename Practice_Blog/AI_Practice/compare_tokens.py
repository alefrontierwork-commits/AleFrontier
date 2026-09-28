import tiktoken

encoding = tiktoken.get_encoding("cl100k_base")
samples = [
    "Hello, how are you today?",
    "안녕하세요, 오늘 기분이 어때요?",
    "",
]

for text in samples:
    ids = encoding.encode(text, disallowed_special=())
    ratio = len(text) / len(ids) if ids else None
    print(repr(text), len(text), len(ids), ratio)
    assert encoding.decode(ids) == text