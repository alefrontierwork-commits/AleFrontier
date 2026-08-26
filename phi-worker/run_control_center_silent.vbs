Set WshShell = CreateObject("WScript.Shell")
WshShell.CurrentDirectory = "C:\AleFrontier\phi-worker"
WshShell.Run """C:\AleFrontier\phi-worker\run_control_center.cmd""", 0, False
