"""Report memory floors for Isaac Sim; this is not a compatibility certification."""

import argparse
import json
import subprocess


MIN_RAM_GB = 32
MIN_VRAM_GB = 16


def assess(ram_gb, gpu_rows):
    if ram_gb is not None and ram_gb < 0:
        raise ValueError("RAM must be nonnegative")
    cards = []
    for row in gpu_rows or []:
        cards.append({
            "name": row["name"],
            "driver": row["driver"],
            "vram_gb": round(row["vram_mib"] / 1024, 2),
            "vram_floor_met": row["vram_mib"] >= MIN_VRAM_GB * 1024,
        })
    return {
        "ram_gb": ram_gb,
        "ram_floor_met": None if ram_gb is None else ram_gb >= MIN_RAM_GB,
        "gpu_query_succeeded": gpu_rows is not None,
        "cards": cards,
        "note": "Only RAM and VRAM floors are checked. GPU model, driver, CPU, OS, and full Isaac Sim compatibility remain unverified.",
    }


def query_gpus(run=subprocess.run):
    try:
        output = run(
            ["nvidia-smi", "--query-gpu=name,memory.total,driver_version", "--format=csv,noheader,nounits"],
            capture_output=True, text=True, timeout=10, check=True,
        ).stdout
    except (OSError, subprocess.SubprocessError):
        return None
    rows = []
    for line in output.splitlines():
        if not line.strip():
            continue
        parts = [part.strip() for part in line.rsplit(",", 2)]
        if len(parts) != 3:
            raise ValueError("unexpected nvidia-smi output")
        rows.append({"name": parts[0], "vram_mib": int(parts[1]), "driver": parts[2]})
    return rows


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--ram-gb", type=float, help="Observed system RAM in GB; omit when unknown")
    args = parser.parse_args()
    print(json.dumps(assess(args.ram_gb, query_gpus()), ensure_ascii=False, indent=2))
