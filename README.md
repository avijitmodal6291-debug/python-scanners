# Python Scanners

This repository contains tools for local-network discovery, TCP port scanning, and HTTPS subdomain discovery.

## Repository Structure

```text
netscan/
  netscan.py
portscan/
  portscan.py
subscan/
  subscan.py
  wordlist.txt
requirements.txt
```

Each scanner has its own directory and README with tool-specific details. Shared dependencies are listed in `requirements.txt` at the repository root.

## Setup

Install the dependencies:

```bash
python3 -m pip install -r requirements.txt
```

## Network Scanner (`netscan/netscan.py`)

Discovers active devices on a local network and displays IP addresses, MAC addresses, and known manufacturers. See [`netscan/README.md`](netscan/README.md) for details.

### How It Works

1. Accepts one or more host addresses or CIDR ranges.
2. Creates Ethernet broadcast frames with ARP requests for the targets.
3. Scapy sends the requests on the local network.
4. Responding devices are listed in a table with IP, MAC, and manufacturer information when available.

### Usage

```bash
sudo python3 netscan/netscan.py -t 192.168.1.10
sudo python3 netscan/netscan.py -t 192.168.1.0/24
sudo python3 netscan/netscan.py -t 192.168.1.10 192.168.1.0/24
```

ARP works only on the local Layer 2 network. Administrator/root privileges may be required to send raw packets.

## Port Scanner (`portscan/portscan.py`)

Checks which TCP ports on an IP address or hostname accept connections. It resolves hostnames, validates the requested port range, and checks ports concurrently using up to 100 workers. See [`portscan/README.md`](portscan/README.md) for details.

### Usage

```bash
python3 portscan/portscan.py 192.168.1.10
python3 portscan/portscan.py 192.168.1.10 20 100
python3 portscan/portscan.py example.com 80 443
```

The first example scans ports 1–65535 by default. Results may print in a different order because checks run concurrently. A port not reported open may be filtered by a firewall or time out.

## Subdomain Scanner (`subscan/subscan.py`)

Tests names from a wordlist by creating HTTPS URLs of the form `https://<word>.<domain>`. It reports URLs returning HTTP status 200. The default wordlist is located beside the script in `subscan/wordlist.txt`. See [`subscan/README.md`](subscan/README.md) for details.

### Usage

```bash
python3 subscan/subscan.py example.com
python3 subscan/subscan.py -w /path/to/subdomains.txt example.com
python3 subscan/subscan.py -t 50 -V example.com
python3 subscan/subscan.py --help
```

Only HTTPS responses with status 200 are reported. Redirects and other success statuses are ignored, and wildcard DNS can produce false positives. Thread count is limited to 100.

## Requirements

- Python 3.10 or newer for `int | None` syntax in `portscan/portscan.py`
- Scapy and PrettyTable for the network scanner
- Requests for the subdomain scanner

## Ethical Use

Use these tools only on networks and systems you own or are explicitly authorized to test. Scanning systems without permission may be illegal or disruptive.
