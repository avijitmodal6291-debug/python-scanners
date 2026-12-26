#!/usr/bin/python3

from argparse import ArgumentParser, ArgumentTypeError
from ipaddress import ip_network
from scapy.all import Ether, ARP, srp, conf
from prettytable import PrettyTable


class NetworkScanner:
    def __init__(self, hosts):
        self.alive = {}

        for host in hosts:
            self.host = host
            packet = self.create_packet()
            answered = self.send_packet(packet)
            if answered:
                self.get_alive(answered)

        self.print_alive()

    def create_packet(self):
        layer1 = Ether(dst="ff:ff:ff:ff:ff:ff")
        layer2 = ARP(pdst=self.host)
        return layer1 / layer2

    def send_packet(self, packet):
        answered, _ = srp(packet, timeout=1, verbose=False)
        if not answered:
            print(f"No host is up for {self.host}")
        return answered

    def get_alive(self, answered):
        for _, received in answered:
            self.alive[received.psrc] = received.hwsrc

    def print_alive(self):
        if not self.alive:
            print("No active hosts found.")
            return

        table = PrettyTable(["IP", "MAC", "VENDOR"])
        for ip, mac in self.alive.items():
            vendor = conf.manufdb._get_manuf(mac) or "Unknown"
            table.add_row([ip, mac, vendor])
        print(table)


def get_args():
    def validate_target(target):
        try:
            ip_network(target, strict=False)
        except ValueError as error:
            raise ArgumentTypeError(f"invalid IPv4 address or network: {target}") from error
        if ":" in target:
            raise ArgumentTypeError("ARP scanning supports IPv4 targets only")
        return target

    parser = ArgumentParser(description="Network Scanner")
    parser.add_argument(
        "-t", "--hosts",
        dest="hosts",
        nargs="+",
        required=True,
        type=validate_target,
        help="Hosts or CIDR ranges to scan (e.g. 192.168.1.0/24)",
    )
    args = parser.parse_args()
    return args.hosts


if __name__ == "__main__":
    hosts = get_args()
    NetworkScanner(hosts)
