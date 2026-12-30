# ARP Spoof Detector and Packet Capture (Linux based ... )

## What is this?
A small Python and Scapy tool with two modes:

1. **ARP spoof detector**: warns you when an IP address suddenly changes its MAC address.
2. **Packet capture**: shows packets on an interface, with an optional filter such as `tcp` or `udp port 53`.

## Why?
ARP has no authentication, so an attacker on your network can pretend to be another device, such as your router. This tool helps you notice that. It is built for learning.

## Install

```bash
sudo apt update
sudo apt install git net-tools python3-scapy libnotify-bin
git clone <your-repo-url>
cd <repo-folder>
```

## Run the tool

```bash
sudo python3 main.py
```

Choose a mode, then enter the interface number.

## Test with arp_test.py

`arp_test.py` sends two ARP replies for the same IP with two fake MAC addresses, so the detector should raise an alert.

**1. Find your interface and IP**

```bash
ifconfig
```

Note the interface name (for example `eth0`, `wlan0` or `enx...`) and the `inet` address next to it.

**2. Edit arp_test.py by hand**

```python
IFACE = "wlan0"              # your interface name
TEST_IP = "192.168.1.250"    # an UNUSED IP on your network
```

`TEST_IP` must be in the same range as your IP, but **not** your own IP, your router's IP or any other device's IP. To check it, run `ping -c 3 192.168.1.250`. No reply usually means it is free.

**3. Start the detector (terminal 1)**

```bash
sudo python3 main.py
```

Choose `1` and select the same interface.

**4. Run the test (terminal 2)**

```bash
sudo python3 arp_test.py
```

**Expected output**

```
Possible ARP spoofing: 192.168.1.250 changed from 02:00:00:00:00:01 to 02:00:00:00:00:02
```

## Note
Use this only on your own network, or one where you have permission.
