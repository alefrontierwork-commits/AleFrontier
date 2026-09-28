import tiktoken

text = "Budget: 100. Destination: Seoul. " + "More notes. " * 10
window = 20
reserve = 5

if not 0 <= reserve <= window:
    raise ValueError("require 0 <= reserve <= window")

enc = tiktoken.get_encoding("cl100k_base")
ids = enc.encode(text, disallowed_special=())
input_budget = window - reserve
kept = ids[-input_budget:] if input_budget else []
remaining = enc.decode(kept)

print("input budget:", input_budget)
print("kept:", len(kept), "dropped:", len(ids) - len(kept))
print("remaining text:", remaining)
print("Budget preserved:", "Budget: 100" in remaining)
print("Destination preserved:", "Destination: Seoul" in remaining)