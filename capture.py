from itertools import count

from scapy.all import sniff

_packet_numbers = count(1)


def packet_summary(packet):
    print(f"{next(_packet_numbers)} {packet.summary()}\n")


def capture_raw_packets(interface=None, traffic_filter=None):
    print("Packet Capturing Started")
    sniff(iface=interface, prn=packet_summary, filter=traffic_filter, store=False)
