import socket


def get_ip():
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as sock:
        sock.connect(("8.8.8.8", 80))
        return sock.getsockname()[0]


def user_details():
    print("-" * 64)
    print(f"User Current IP {get_ip()}")
    print("-" * 64)


def list_interfaces():
    interfaces = dict(socket.if_nameindex())
    for index, name in interfaces.items():
        print(f"{index} -> {name}")
    return interfaces


def select_interface(interfaces):
    while True:
        try:
            selected = interfaces[int(input("Enter the interface number ... "))]
        except (ValueError, KeyError):
            print("Invalid interface number, try again")
            continue
        print(f"Your Selected interface -> {selected}")
        return selected
