from datetime import datetime

from scapy.all import ARP, ICMP, IP, TCP, UDP, IPv6, conf, get_if_list, sniff

PACKET_LIMIT = 100


def interface_description(name):
    try:
        device = conf.ifaces.dev_from_name(name)
        description = getattr(device, "description", None)
        if description:
            return description
    except Exception:
        pass
    return name


def packet_details(packet):
    source = getattr(packet, "src", "-") or "-"
    destination = getattr(packet, "dst", "-") or "-"
    protocol = "Unknown"

    if packet.haslayer(IP):
        ip = packet[IP]
        source, destination = ip.src, ip.dst
        if packet.haslayer(TCP):
            protocol = "TCP"
        elif packet.haslayer(UDP):
            protocol = "UDP"
        elif packet.haslayer(ICMP):
            protocol = "ICMP"
        else:
            protocol = f"IPv4({ip.proto})"
    elif packet.haslayer(IPv6):
        ip = packet[IPv6]
        source, destination = ip.src, ip.dst
        if packet.haslayer(TCP):
            protocol = "TCP"
        elif packet.haslayer(UDP):
            protocol = "UDP"
        elif packet.haslayer("ICMPv6EchoRequest") or packet.haslayer("ICMPv6EchoReply"):
            protocol = "ICMPv6"
        else:
            protocol = f"IPv6({ip.nh})"
    elif packet.haslayer(ARP):
        source, destination = packet[ARP].psrc, packet[ARP].pdst
        protocol = "ARP"

    if packet.haslayer(TCP):
        source = f"{source}:{packet[TCP].sport}"
        destination = f"{destination}:{packet[TCP].dport}"
    elif packet.haslayer(UDP):
        source = f"{source}:{packet[UDP].sport}"
        destination = f"{destination}:{packet[UDP].dport}"

    timestamp = datetime.fromtimestamp(float(packet.time)).strftime("%H:%M:%S.%f")[:-3]
    return timestamp, source, destination, protocol, len(packet)


def main():
    devices = get_if_list()
    if not devices:
        print("No capture interfaces found. Check that Npcap is installed.")
        return

    print("Packet Capturing - local interface analyzer")
    print("Choose an interface you own or are authorized to inspect.\n")
    for number, name in enumerate(devices, start=1):
        print(f"{number}. {interface_description(name)}\n   {name}")

    try:
        selected = int(input("\nInterface number: "))
        if not 1 <= selected <= len(devices):
            raise ValueError
    except ValueError:
        print("Invalid interface number.")
        return

    capture_filter = input("Capture filter (BPF syntax; leave blank for all visible packets): ").strip()
    print(f"\nCapturing on {interface_description(devices[selected - 1])}. Up to 100 packets.\n")
    print(f"{'Time':<12} | {'Len':>6} | {'Proto':<10} | {'Source':<32} | Destination")
    print("-" * 104)
    packet_count = 0

    def show_packet(packet):
        nonlocal packet_count
        timestamp, source, destination, protocol, length = packet_details(packet)
        packet_count += 1
        print(f"{timestamp:<12} | {length:6d} | {protocol:<10} | {source:<32} | {destination}", flush=True)

    try:
        sniff(
            iface=devices[selected - 1],
            count=PACKET_LIMIT,
            filter=capture_filter or None,
            prn=show_packet,
            store=False,
        )
    except PermissionError:
        print("Capture permission denied. Try running the terminal as Administrator.")
    except Exception as error:
        print(f"Capture error: {error}")
    finally:
        print(f"\nCapture stopped. Displayed {packet_count} packet(s).")


if __name__ == "__main__":
    main()
