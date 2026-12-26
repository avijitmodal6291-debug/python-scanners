#!/usr/bin/python3

import sys
import socket
from concurrent.futures import ThreadPoolExecutor, as_completed


def parse_args():
    if len(sys.argv) < 2 or len(sys.argv) > 4:
        print(f"Usage: {sys.argv[0]} <IP/HOST> [START] [END]", file=sys.stderr)
        sys.exit(1)

    target = sys.argv[1]
    try:
        ip = socket.gethostbyname(target)
        start = int(sys.argv[2]) if len(sys.argv) >= 3 else 1
        end = int(sys.argv[3]) if len(sys.argv) >= 4 else 65535
    except socket.gaierror:
        print(f"Error: Could not resolve hostname '{target}'", file=sys.stderr)
        sys.exit(1)
    except ValueError:
        print("Error: START and END ports must be integers.", file=sys.stderr)
        sys.exit(1)

    if not (1 <= start <= end <= 65535):
        print("Error: Ports must be between 1 and 65535, with START <= END.", file=sys.stderr)
        sys.exit(1)

    return ip, start, end


def check_port_status(ip: str, port: int) -> int | None:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.settimeout(1.0)
        if s.connect_ex((ip, port)) == 0:
            return port
    return None


def main():
    ip, start, end = parse_args()
    print(f"Scanning {ip} (ports {start}-{end})...")

    try:
        with ThreadPoolExecutor(max_workers=100) as executor:
            futures = [
                executor.submit(check_port_status, ip, port)
                for port in range(start, end + 1)
            ]
            for future in as_completed(futures):
                open_port = future.result()
                if open_port is not None:
                    print(f"Open Port Found [{open_port}]")
    except KeyboardInterrupt:
        print("\nScan aborted by user.", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
