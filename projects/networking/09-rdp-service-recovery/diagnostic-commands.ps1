# Read-only RDP listener diagnostics; no registry changes.
(Get-CimInstance Win32_OperatingSystem).Caption
Get-Service TermService,UmRdpService
qwinsta
Get-NetTCPConnection -LocalPort 3389 -State Listen -ErrorAction SilentlyContinue
Get-ItemPropertyValue 'HKLM:\SYSTEM\CurrentControlSet\Control\Terminal Server' -Name fDenyTSConnections
Get-ItemProperty 'HKLM:\SYSTEM\CurrentControlSet\Control\Terminal Server\WinStations\RDP-Tcp' | Select-Object fEnableWinStation,PortNumber,UserAuthentication
