#!/usr/bin/python3

from argparse import ArgumentParser, FileType
from pathlib import Path
from threading import Lock, Thread
from requests import get, exceptions
from time import time

subdomains = []
words_lock = Lock()


def prepare_args():
    """Prepare command-line arguments."""

    parser = ArgumentParser(
        description="Python Based Fast Sub Domain Finder",
        epilog="Example: %(prog)s --wordlist subscan/wordlist.txt --threads 50 -V example.com",
    )
    parser.add_argument("domain", help="Base domain name, without a scheme")
    parser.add_argument(
        "-w",
        "--wordlist",
        dest="wordlist",
        metavar="",
        type=FileType("r", encoding="utf-8"),
        help="Wordlist Of Sub Domains",
        default=None,
    )
    parser.add_argument("-t", "--threads", dest="threads", metavar="", type=int, help="Threads to use (1-100)", default=50)
    parser.add_argument("-V", "--verbose", action="store_true", help="Verbose Output")
    parser.add_argument("-v", "--version", action="version", help="Print Version", version="%(prog)s 1.0")
    args = parser.parse_args()
    if not 1 <= args.threads <= 100:
        parser.error("thread count must be between 1 and 100")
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
        with words_lock:
            try:
                word = next(words)
            except StopIteration:
                return

        url = f"https://{word}.{arguments.domain}"
        try:
            with get(url, timeout=5, stream=True) as request:
                if request.status_code == 200:
                    subdomains.append(url)
                    if arguments.verbose:
                        print(url)
        except exceptions.RequestException:
            continue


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
