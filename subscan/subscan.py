#!/usr/bin/python3

from argparse import ArgumentParser, FileType
from pathlib import Path
from threading import Thread
from requests import get, exceptions
from time import time

subdomains = []


def prepare_args():
    """Prepare command-line arguments."""

    parser = ArgumentParser(
        description="Python Based Fast Sub Domain Finder",
        usage="%(prog)s google.com",
        epilog="Example - %(prog)s -w /usr/share/wordlists/wordlist.txt -t 500 -V google.com",
    )
    parser.add_argument(metavar="Domain", dest="domain", help="Domain Name")
    parser.add_argument(
        "-w",
        "--wordlist",
        dest="wordlist",
        metavar="",
        type=FileType("r"),
        help="Wordlist Of Sub Domains",
        default=None,
    )
    parser.add_argument("-t", "--threads", dest="threads", metavar="", type=int, help="Threads To Use", default=500)
    parser.add_argument("-V", "--verbose", action="store_true", help="Verbose Output")
    parser.add_argument("-v", "--version", action="version", help="Print Version", version="%(prog)s 1.0")
    args = parser.parse_args()
    if args.wordlist is None:
        args.wordlist = Path(__file__).with_name("wordlist.txt").open(encoding="utf-8")
    return args


def prepare_words():
    """Yield subdomain names from the wordlist."""

    words = arguments.wordlist.read().split()
    for word in words:
        yield word


def check_subdomain():
    """Check subdomains for a 200 HTTP status response."""

    while True:
        try:
            word = next(words)
            url = f"https://{word}.{arguments.domain}"
            request = get(url, timeout=5)
            if request.status_code == 200:
                subdomains.append(url)
                if arguments.verbose:
                    print(url)
        except (exceptions.ConnectionError, exceptions.ReadTimeout):
            continue
        except StopIteration:
            break


def prepare_threads():
    """Create, start, and join worker threads."""

    thread_list = []
    for _ in range(arguments.threads):
        thread_list.append(Thread(target=check_subdomain))

    for thread in thread_list:
        thread.start()

    for thread in thread_list:
        thread.join()


if __name__ == "__main__":
    arguments = prepare_args()
    start_time = time()
    words = prepare_words()
    prepare_threads()
    end_time = time()
    print("Sub Domains Found - \n" + "\n".join(subdomains))
    print(f"Time Taken - {round(end_time - start_time, 2)}")
