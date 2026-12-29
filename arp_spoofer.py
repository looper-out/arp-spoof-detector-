import time
from scapy.all import Ether, ARP, sendp

IFACE = "enx66967af6009f"              # same interface as the detector
TEST_IP = "10.30.22.11"    # pick an unused IP on your network

for mac in ["02:00:00:00:00:01", "02:00:00:00:00:02"]:
    pkt = Ether(src=mac, dst="ff:ff:ff:ff:ff:ff") / ARP(
        op=2, psrc=TEST_IP, hwsrc=mac, pdst=TEST_IP, hwdst="ff:ff:ff:ff:ff:ff"
    )
    sendp(pkt, iface=IFACE, verbose=False)
    time.sleep(2)