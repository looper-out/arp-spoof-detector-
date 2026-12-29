from capture import capture_raw_packets


def arp_monitor(interface):
    capture_raw_packets(interface, "arp")
