"""Read-only GPU and PyTorch CUDA diagnostics."""

import json
import subprocess


def diagnose(run=subprocess.run, torch_module=None):
    result = {"nvidia_smi": "unavailable", "gpus": [], "torch_cuda_available": None}
    try:
        output = run(
            ["nvidia-smi", "--query-gpu=name,driver_version,memory.total", "--format=csv,noheader,nounits"],
            capture_output=True, text=True, timeout=10, check=True,
        ).stdout
        result["gpus"] = [dict(zip(("name", "driver", "memory_mib"), map(str.strip, line.split(",", 2)))) for line in output.splitlines() if line.strip()]
        result["nvidia_smi"] = "ok"
    except (OSError, subprocess.SubprocessError):
        pass
    if torch_module is None:
        try:
            import torch as torch_module
        except ImportError:
            result["torch"] = "not installed"
            return result
    result["torch"] = str(torch_module.__version__)
    result["torch_cuda_available"] = bool(torch_module.cuda.is_available())
    return result


if __name__ == "__main__":
    print(json.dumps(diagnose(), ensure_ascii=False, indent=2))
