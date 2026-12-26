#!/usr/bin/python3

from argparse import ArgumentParser
import sys
import socket
from concurrent.futures import ThreadPoolExecutor, as_completed


def parse_args(argv=None):
    parser = ArgumentParser(description="Scan a TCP port range on a host.")
    parser.add_argument("target", help="Target IPv4 address or hostname")
    parser.add_argument("start", nargs="?", type=int, default=1, metavar="START")
    parser.add_argument("end", nargs="?", type=int, default=65535, metavar="END")
    args = parser.parse_args(argv)

    if not (1 <= args.start <= args.end <= 65535):
        parser.error("ports must be between 1 and 65535, with START <= END")

    try:
        ip = socket.gethostbyname(args.target)
    except socket.gaierror as error:
        parser.error(f"could not resolve hostname {args.target!r}: {error}")

    return ip, args.start, args.end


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
            for batch_start in range(start, end + 1, 1000):
                batch_end = min(batch_start + 999, end)
                futures = [
                    executor.submit(check_port_status, ip, port)
                    for port in range(batch_start, batch_end + 1)
                ]
                for future in as_completed(futures):
                    open_port = future.result()
                    if open_port is not None:
                        print(f"Open Port Found [{open_port}]")
    except KeyboardInterrupt:
        print("\nScan aborted by user.")
        sys.exit(1)


if __name__ == "__main__":
    main()
