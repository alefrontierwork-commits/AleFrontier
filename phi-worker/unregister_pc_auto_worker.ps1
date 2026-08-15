$name = 'AleFrontier PC Auto Worker'
schtasks.exe /end /tn $name 2>$null
schtasks.exe /delete /tn $name /f
