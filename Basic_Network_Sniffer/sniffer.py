from scapy.all import *

def packet_callback(packet):
    print("=" * 50)
    print(packet.summary())

    if packet.haslayer(IP):
        print("Source IP:", packet[IP].src)
        print("Destination IP:", packet[IP].dst)
        print("Protocol:", packet[IP].proto)

print("Starting Network Sniffer...")
sniff(prn=packet_callback, count=10)