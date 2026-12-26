# Exercise 2: Network Packet Display

Lists available network interfaces, lets you select one, and displays up to 100 packets with source, destination, protocol, ports when available, and packet size.

## Requirements and run

Install Python 3.10 or later, Npcap, and the Scapy dependency. In PowerShell, from this folder:

```powershell
python -m pip install -r requirements.txt
python main.py
```

Run the terminal as Administrator if packet capture permission is denied. Enter an optional BPF capture filter or leave it blank to capture all visible packets.
