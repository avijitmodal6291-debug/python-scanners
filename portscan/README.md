# TCP Port Scanner

`portscan.py` checks whether TCP ports on one IPv4 address or hostname accept connections. It resolves hostnames and tests ports concurrently with up to 100 worker threads.

## How it works

1. Parses a target and an optional inclusive start/end port range.
2. Resolves the target to an IPv4 address.
3. Opens TCP connections with a one-second timeout.
4. Reports ports for which a connection succeeds.

Ports are processed in bounded batches to avoid queuing the entire range at once.

## Usage

From the repository root:

```bash
python3 portscan/portscan.py --help
python3 portscan/portscan.py 192.168.1.10
python3 portscan/portscan.py 192.168.1.10 20 100
python3 portscan/portscan.py example.com 80 443
```

If omitted, the range defaults to ports 1 through 65535. A port not reported open may be filtered or unreachable, not necessarily closed. Scan only systems you own or are authorized to test.
