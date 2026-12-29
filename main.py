from arp import arp_monitor
from banner import show_banner
from capture import capture_raw_packets
from interfaces import list_interfaces, select_interface, user_details


def main():
    show_banner()
    print("-" * 33)
    print("Enter Your choice")
    print("-" * 33)
    print("1 -> ARP spoof detector")
    print("2 -> Packet capture")
    mode = input("-> ").strip()

    if mode not in ("1", "2"):
        print("Invalid choice, enter 1 or 2")
        return

    user_details()
    interface = select_interface(list_interfaces())

    if mode == "1":
        arp_monitor(interface)
    else:
        packet_filter = input("Enter your type of Packets \n").strip() or None
        capture_raw_packets(interface, packet_filter)


if __name__ == "__main__":
    main()
