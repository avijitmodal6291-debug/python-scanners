# Network Scanner

`netscan.py` sends ARP requests to IPv4 hosts or networks on your local network and prints the IP, MAC address, and manufacturer for devices that reply.

## How it works

1. Parses one or more IPv4 addresses or CIDR ranges from `-t`/`--hosts`.
2. Builds an Ethernet broadcast frame containing an ARP request.
3. Sends the request with Scapy and collects replies.
4. Looks up manufacturer information from Scapy's local database and prints a table.

## Setup and usage

From the repository root, install dependencies:

```bash
python3 -m pip install -r requirements.txt
```

Scan one host or a local subnet:

```bash
sudo python3 netscan/netscan.py -t 192.168.1.10
sudo python3 netscan/netscan.py -t 192.168.1.0/24
sudo python3 netscan/netscan.py -t 192.168.1.10 192.168.1.0/24
```

Run `python3 netscan/netscan.py --help` for command-line help. Raw packet access may require administrator/root privileges.

## Scope and limitations

ARP scanning only works on the same Layer 2 network and supports IPv4. Devices on other VLANs or devices that do not respond to ARP will not be listed. Scan only networks you own or are authorized to test.
