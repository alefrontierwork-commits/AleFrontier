# PC worker setup

Copy the `phi-worker` folder from the laptop to the PC as `C:\AleFrontier\phi-worker`.

Install Python 3.11+ from [python.org](https://www.python.org/downloads/windows/) and select **Add Python to PATH**. No additional Python packages are needed.

On the PC, register the automatic local-Qwen worker once. It starts at logon and polls the local shared folder every five seconds:

```powershell
powershell -ExecutionPolicy Bypass -File C:\AleFrontier\phi-worker\register_pc_auto_worker.ps1
```

For a one-time diagnostic run:

```powershell
C:\AleFrontier\phi-worker\run_pc_auto_worker.cmd --once
```
