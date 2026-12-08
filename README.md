# DNS Health Checker

A lightweight Python command-line tool for checking DNS record availability and query response times.

## Features

- A, AAAA, NS, MX and SOA record checks
- SPF and DMARC record detection
- Query response times in milliseconds
- Pass, warning and error reporting
- Record coverage summary

## Installation

Requires Python 3 and an internet connection.

```bash
python -m pip install -r requirements.txt
```

## Usage

```bash
python health_checker.py google.com
python health_checker.py cloudflare.com
python health_checker.py nonexistent-test.invalid
python health_checker.py --help
```

## Limitations

Record presence does not prove correct configuration. Missing optional records may be intentional. SPF and DMARC checks detect presence, not policy validity. Response times depend on the configured recursive resolver and caching. Coverage is not a definitive health score.

## Project Demonstration

### Successful DNS Health Check

![Successful Scan](./successful-scan.png)

### Error Handling

![Error Handling](./error-handling.png)

### Command-Line Interface

![Help Menu](./help-menu.png)
