# Python Network and Port Scanners

This repository contains tools for local-network discovery, TCP port scanning, and HTTPS subdomain discovery.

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

Results may appear in a different order because connections are checked concurrently. An unreported port is not necessarily closed; a firewall or timeout may hide it.

## Subdomain Scanner (`subscan.py`)

A threaded HTTPS subdomain finder that combines names from a wordlist with a target domain and reports combinations that respond with HTTP status 200.

### How It Works

1. The script accepts a base domain, a wordlist, a thread count, and an optional verbose flag.
2. It reads each wordlist entry and constructs `https://<word>.<domain>`.
3. Each thread removes or consumes words through a shared generator and sends an HTTPS GET request.
4. URLs with HTTP status 200 are collected.
5. The script prints discovered URLs and the total scan time. An `-v` or `--version` option prints version 1.0.

### Subdomain Scanner Usage

Use the default `wordlist.txt` and 500 threads:

```bash
python3 subscan.py example.com
```

Use a custom wordlist:

```bash
python3 subscan.py -w /path/to/subdomains.txt example.com
```

Use fewer threads and print matches as they are found:

```bash
python3 subscan.py -t 50 -V example.com
```

Show command help:

```bash
python3 subscan.py --help
```

### Subdomain Scanner Limitations

- Only HTTPS URLs are tested.
- Only HTTP status 200 is considered a match; redirects and other success statuses are ignored.
- Connection errors and timeouts are skipped.
- Wildcard DNS or catch-all web servers can produce false positives.
- A high thread count can overwhelm the network or target server.
- The default timeout is five seconds.

## Requirements

- Python 3.10 or newer for `int | None` syntax in `portscan.py`
- Scapy and PrettyTable for `netscan.py`
- Requests for `subscan.py`

Install dependencies:

```bash
python3 -m pip install -r requirements.txt
```

## Ethical Use

Use these tools only on networks and systems you own or are explicitly authorized to test. Scanning systems without permission may be illegal or disruptive.
