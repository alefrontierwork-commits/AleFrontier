# Gmail API read-only setup

1. In [Google Cloud Console](https://console.cloud.google.com/), enable **Gmail API**.
2. Create an OAuth client of type **Desktop app** and download its JSON.
3. Move that file to `C:\AleFrontier\phi-worker\credentials.json`.
4. Run `C:\AleFrontier\phi-worker\run_gmail_api_poll.cmd` and approve only Gmail read access.

The local token is saved to `C:\Users\ahnse\AleFrontier\gmail-token.json`. Do not commit or share either file. The app requests only `https://www.googleapis.com/auth/gmail.readonly`; it cannot send, delete, label, archive, or fetch attachments.

## Automatic polling

Run PowerShell as your normal Windows user:

```powershell
Set-ExecutionPolicy -Scope Process Bypass
C:\AleFrontier\phi-worker\register_gmail_poll_task.ps1
```

This registers `AleFrontier Gmail Read-Only Poll` every 15 minutes while you are logged in. To stop it:

```powershell
C:\AleFrontier\phi-worker\unregister_gmail_poll_task.ps1
```
