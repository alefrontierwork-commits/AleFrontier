# PC worker setup

Copy the `phi-worker` folder from the laptop to the PC as `C:\AleFrontier\phi-worker`.

Install Python 3.11+ from [python.org](https://www.python.org/downloads/windows/) and select **Add Python to PATH**. No additional Python packages are needed.

On the PC, open a new PowerShell and configure the shared Google Drive folder:

```powershell
$env:ALEFRONTIER_PC_QUEUE = 'I:\내 드라이브\AleFrontier-PC-Queue'
[Environment]::SetEnvironmentVariable('ALEFRONTIER_PC_QUEUE', 'I:\내 드라이브\AleFrontier-PC-Queue', 'User')
```

Verify installation:

```powershell
C:\AleFrontier\phi-worker\run_pc_sync.cmd claim --worker-id pc-main
```
