# Python Versions of the Six Training Apps

Each numbered folder contains a Python `main.py` and a short README with run instructions. These translations keep the behavior of the current C++ exercises, including the manually controlled Snake game and automatic parking entry/exit times.

## Requirements

- Python 3.10 or later
- Windows for the Snake game, which reads keys directly from the terminal
- Npcap and Scapy for packet capture. In `02_Packet_Display`, install its dependency with `python -m pip install -r requirements.txt`.

## Run

Open PowerShell, change into an exercise folder, and run `python main.py`. For example:

```powershell
cd .\01_Array_Processing
python main.py
```

For packet capture, run the terminal as Administrator if the selected interface requires elevated access.
