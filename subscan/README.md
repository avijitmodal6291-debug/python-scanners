# HTTPS Subdomain Scanner

`subscan.py` checks names from a wordlist by requesting `https://<name>.<domain>` and reports endpoints that return HTTP status 200. The bundled `wordlist.txt` is used unless `--wordlist` is specified.

## How it works

1. Loads candidate names from the selected wordlist.
2. Uses a configurable number of worker threads (1–100; default 50).
3. Checks each candidate over HTTPS with a five-second timeout.
4. Prints successful URLs and the total scan duration.

## Usage

From the repository root:

```bash
python3 subscan/subscan.py --help
python3 subscan/subscan.py example.com
python3 subscan/subscan.py --wordlist /path/to/names.txt example.com
python3 subscan/subscan.py --threads 20 --verbose example.com
```

The default wordlist is found next to `subscan.py`, even when the script is launched from another working directory. Only status 200 is reported; redirects and other success codes are excluded. Wildcard DNS and catch-all web servers can cause false positives.

Use this scanner only for domains you own or are explicitly authorized to test. Keep the thread count appropriate for the target and your network.
