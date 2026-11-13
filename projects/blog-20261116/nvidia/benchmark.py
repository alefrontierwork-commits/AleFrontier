"""Measure matrix multiplication after warmup; requires PyTorch."""

import argparse
import json
import statistics
import time


def measure(torch, device, size=512, repeats=10):
    if size < 1 or repeats < 1:
        raise ValueError("size and repeats must be positive")
    a = torch.ones((size, size), device=device)
    b = torch.ones((size, size), device=device)
    for _ in range(3):
        torch.mm(a, b)
    if device == "cuda":
        torch.cuda.synchronize()
    times = []
    for _ in range(repeats):
        start = time.perf_counter()
        torch.mm(a, b)
        if device == "cuda":
            torch.cuda.synchronize()
        times.append((time.perf_counter() - start) * 1000)
    return {"device": device, "size": size, "repeats": repeats, "median_ms": statistics.median(times), "samples_ms": times}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--size", type=int, default=512)
    parser.add_argument("--repeats", type=int, default=10)
    args = parser.parse_args()
    import torch
    results = [measure(torch, "cpu", args.size, args.repeats)]
    if torch.cuda.is_available():
        results.append(measure(torch, "cuda", args.size, args.repeats))
    print(json.dumps({"torch": torch.__version__, "results": results}, indent=2))
