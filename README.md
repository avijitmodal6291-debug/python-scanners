# Python Network and Port Scanners

This repository contains a local-network ARP scanner and a TCP port scanner.

## Network Scanner (`netscan.py`)

A lightweight Python ARP scanner that discovers active devices on a local network and displays their IP addresses, MAC addresses, and known manufacturers.

### How It Works

1. The program accepts one or more host addresses or CIDR ranges.
2. It creates an Ethernet broadcast frame containing an ARP request for each target.
3. Scapy sends the requests on the local network.
4. Devices that respond are recorded by IP and MAC address.
5. A table is printed with the discovered devices and, when available, their manufacturer information.

### Network Scanner Usage

Install the dependencies:

```bash
python3 -m pip install -r requirements.txt
```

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

On Windows, run the terminal with an appropriate elevated privilege level and omit `sudo`:

```powershell
python netscan.py -t 192.168.1.0/24
```

### Network Scanner Limitations

- ARP works only on the local Layer 2 network.
- Devices that block ARP replies or are isolated on another VLAN may not appear.
- Administrator/root privileges may be required to send raw packets.

## Port Scanner (`portscan.py`)

A concurrent TCP port scanner that resolves a hostname or IP address and checks whether selected ports accept connections.

### How It Works

1. The script reads a target, optional starting port, and optional ending port from the command line.
2. Hostnames are resolved to an IPv4 address with `socket.gethostbyname()`.
3. The port range is validated so it remains within 1–65535 and starts before or at the end port.
4. `ThreadPoolExecutor` creates up to 100 worker tasks.
5. Each worker uses `socket.connect_ex()` to test a TCP connection.
6. A port is reported when the connection succeeds; results are printed as workers complete.

### Port Scanner Usage

The syntax is:

```text
python3 portscan.py <IP/HOST> [START] [END]
```

Scan ports 1–65535 on a host:

```bash
python3 portscan.py 192.168.1.10
```

Scan a custom range:

```bash
python3 portscan.py 192.168.1.10 20 100
```

Scan a hostname:

```bash
python3 portscan.py example.com 80 443
```

### Port Scanner Example Output

```text
Scanning 192.168.1.10 (ports 20-100)...
Open Port Found [22]
Open Port Found [80]
```

The results may appear in a different order because connections are checked concurrently. An unreported port is not necessarily closed; a firewall or timeout may hide it.

### Requirements

- Python 3.10 or newer for `int | None` syntax
- Python 3
- Scapy and PrettyTable for `netscan.py`

Install the optional repository dependencies:

```bash
python3 -m pip install -r requirements.txt
```

## Ethical Use

Use these tools only on networks and systems you own or are explicitly authorized to test. Port scanning or ARP scanning systems without permission may be illegal or disruptive.
