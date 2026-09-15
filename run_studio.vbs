Option Explicit
Dim shell, fs, root, python, entry
Set shell = CreateObject("WScript.Shell")
Set fs = CreateObject("Scripting.FileSystemObject")
root = fs.GetParentFolderName(WScript.ScriptFullName)
python = fs.BuildPath(root, "phi-worker\.venv\Scripts\pythonw.exe")
entry = fs.BuildPath(root, "phi-worker\studio_app.py")
If Not fs.FileExists(python) Then
    MsgBox "Python environment missing. Run phi-worker/setup_pc_environment.ps1 first.", 16, "AleFrontier Studio"
    WScript.Quit 1
End If
shell.CurrentDirectory = root
shell.Run """" & python & """ """ & entry & """", 1, False
