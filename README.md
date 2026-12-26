# Python Network Scanner

A lightweight Python ARP network scanner that discovers active devices on a local network and displays their IP addresses, MAC addresses, and known manufacturers.

## How It Works

1. The program accepts one or more host addresses or CIDR ranges.
2. It creates an Ethernet broadcast frame containing an ARP request for each target.
3. Scapy sends the requests on the local network.
4. Devices that respond are recorded by IP and MAC address.
5. A table is printed with the discovered devices and, when available, their manufacturer information.

## Requirements

- Python 3
- Scapy
- PrettyTable
- A network interface with access to the local network
- Administrator/root privileges may be required to send raw packets

Install the dependencies:

```bash
python3 -m pip install -r requirements.txt
```

## Usage

Scan a single IP address:

```bash
sudo python3 netscan.py -t 192.168.1.10
```

Scan an entire subnet:

```bash
sudo python3 netscan.py -t 192.168.1.0/24
```

Scan multiple targets:

```bash
sudo python3 netscan.py -t 192.168.1.10 192.168.1.0/24
```

On Windows, run the command prompt or terminal with an appropriate elevated privilege level and omit `sudo`:

```powershell
python netscan.py -t 192.168.1.0/24
```

View command help:

```bash
python3 netscan.py --help
```

## Example Output

```text
+----------------+-------------------+----------------+
| IP             | MAC               | VENDOR         |
+----------------+-------------------+----------------+
| 192.168.1.1    | aa:bb:cc:dd:ee:ff | Manufacturer   |
+----------------+-------------------+----------------+
```

Vendor names depend on Scapy's local manufacturer database.

## Limitations

- This scanner uses ARP, so it works only on the local Layer 2 network.
- The scan may not see devices that block ARP replies or are isolated on another VLAN.
- The timeout is fixed at one second.
- Scanning networks you do not own or administer may require permission.

## Ethical Use

Use this tool only on networks and systems you own or are explicitly authorized to test.
