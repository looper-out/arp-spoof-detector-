import time 
import socket 
import subprocess 
import os
from scapy.all import Ether , ARP , sniff 

pkt_count = 1
interface_library = {}
traffic_filter = None
selected_face = None
ip_mac_table = {}


def banner():
    return r""" _                             
| | ___   ___  _ __   ___ _ __ 
| |/ _ \ / _ \| '_ \ / _ \ '__|
| | (_) | (_) | |_) |  __/ |   
|_|\___/ \___/| .__/ \___|_|   
              |_|              """

# Purple color
print("\033[1;95m" + banner() + "\033[0m")

def get_ip():
    address = socket.socket(socket.AF_INET,socket.SOCK_DGRAM)
    address.connect(("8.8.8.8",80))
    ip_address = address.getsockname()[0]
    return ip_address

def user_details():
    banner()
    print("----------------------------------------------------------------")
    print(f"User Current IP {get_ip()}")
    print("----------------------------------------------------------------")


def list_interface():
    # listing interface
    
    for count , inter in socket.if_nameindex():
        # inter = interface 
        interface_library[count] = inter
        print(f"{count} -> {inter}")

def interface_selection(ask_filter):
    user_input = int(input("Enter the interface number ..."))
    selected_face = interface_library[user_input]

    print(f"Your Selected interface -> {selected_face}")

    if ask_filter == True:
        traffic_filter = input("Enter your type of Packets \n").strip()
        return selected_face, traffic_filter
    return selected_face



def packet_summary(packet):
    global pkt_count
    print(f"{pkt_count} {packet.summary()}\n")
    pkt_count += 1

def notify(message):
    cmd = ["notify-send", "ARP Detector", message]

    # Under sudo, send the popup to your own desktop session, not root's
    user = os.environ.get("SUDO_USER")
    if user:
        uid = os.environ["SUDO_UID"]
        bus = f"DBUS_SESSION_BUS_ADDRESS=unix:path=/run/user/{uid}/bus"
        cmd = ["sudo", "-u", user, "env", bus] + cmd

    subprocess.run(cmd, check=False)

def arp_detector(packet):
    if not packet.haslayer(ARP):
        return

    sender_ip = packet[ARP].psrc
    sender_mac = packet[ARP].hwsrc
    receiver_ip = packet[ARP].pdst
    receiver_mac = packet[ARP].hwdst
    op_code = packet[ARP].op

    print(f"{sender_ip} ({sender_mac}) -> {receiver_ip} ({receiver_mac}) -> OP Code -> {op_code}")

    # 0.0.0.0 is a device checking if an address is free, not a real owner
    if sender_ip == "0.0.0.0":
        return

    old_mac = ip_mac_table.get(sender_ip)
    if old_mac and old_mac != sender_mac:
        message = f"Possible ARP spoofing: {sender_ip} changed from {old_mac} to {sender_mac}"
        notify(message)
        print(message)

    ip_mac_table[sender_ip] = sender_mac

def capturing_raw_packets(INTERFACE=None,traffic_filter=None):
    # before selection all default all packets reserver 
    # after selection Selected Packet Filter only list  ...  
    print("Packet Capturing Started ")
    sniff(iface = INTERFACE , prn = packet_summary , filter = traffic_filter , store = False)



    
def user_mod():
    print("-" * 33)
    print("Enter Your choice")
    print("-" * 33)
    print("1 -> ARP spoof detector")
    print("2 -> Packet capture")
    mode = input("-> ").strip()

    ## Pre function Calling 

    #  1 -> User Details
    #  2 -> Listing Interfaces 
    #  3 -> interface Selection  ... 

    user_details()
    list_interface()

    if mode not in ("1", "2"):
        print("Invalid choice, enter 1 or 2")
        return

    if mode == "1":
        iface = interface_selection(ask_filter=False)
        print("ARP Spoof Detector Started ")
        sniff(iface = iface , prn = arp_detector , filter = "arp" , store = False)
    else:
        iface, packet_filter = interface_selection(ask_filter=True)
        capturing_raw_packets(iface,packet_filter)


if __name__ == "__main__":
    user_mod()