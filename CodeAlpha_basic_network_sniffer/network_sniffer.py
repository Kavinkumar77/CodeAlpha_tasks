from scapy.all import sniff
from scapy.layers.inet import IP, TCP, UDP
from scapy.packet import Raw

def analyze_packet(packet):
    # Ignore non-IP packets
    if not packet.haslayer(IP):
        return

    print("\n---------- PACKET CAPTURED ----------")

    ip = packet[IP]
    print("Source IP      :", ip.src)
    print("Destination IP :", ip.dst)
    print("Protocol       :", ip.proto)

    # TCP packets
    if packet.haslayer(TCP):
        tcp = packet[TCP]
        print("Protocol Name  : TCP")
        print("Source Port    :", tcp.sport)
        print("Destination Port:", tcp.dport)

    # UDP packets
    elif packet.haslayer(UDP):
        udp = packet[UDP]
        print("Protocol Name  : UDP")
        print("Source Port    :", udp.sport)
        print("Destination Port:", udp.dport)

    # Payload
    if packet.haslayer(Raw):
        print("Payload Data   :", packet[Raw].load[:50])
    else:
        print("Payload Data   : No Data")

    print("------------------------------------")

def start_sniffer():
    print("Starting Network Sniffer...")
    print("Press CTRL + C to stop\n")
    sniff(prn=analyze_packet, store=False)

start_sniffer()
