# Read-only verification; run in an authorized lab client.
# Uses an ordinary public test address, not a private infrastructure identifier.
Get-NetIPConfiguration
Get-NetRoute -DestinationPrefix '0.0.0.0/0'
Test-ComputerSecureChannel
Resolve-DnsName google.com
Test-Connection 1.1.1.1 -Count 4
