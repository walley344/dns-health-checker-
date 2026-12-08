import argparse
import time
import dns.resolver
import dns.exception


def health_check(domain):
    resolver = dns.resolver.Resolver()
    resolver.lifetime = 5
    domain = domain.rstrip('.') + '.'
    checks = [
        (domain, 'A', 'IPv4 resolution', None),
        (domain, 'AAAA', 'IPv6 resolution', None),
        (domain, 'NS', 'Nameserver configuration', None),
        (domain, 'MX', 'Mail server configuration', None),
        (domain, 'SOA', 'Zone configuration', None),
        (domain, 'TXT', 'SPF email security', 'v=spf1'),
        ('_dmarc.' + domain, 'TXT', 'DMARC email security', 'v=dmarc1'),
    ]
    passed = 0
    print(f'\nDNS Health Check: {domain}')
    print('=' * 45)
    for host, kind, label, prefix in checks:
        try:
            start = time.perf_counter()
            answers = resolver.resolve(host, kind)
            elapsed = (time.perf_counter() - start) * 1000
            records = [r.to_text() for r in answers]
            if prefix:
                records = [b''.join(r.strings).decode('utf-8', errors='replace')
                           for r in answers]
                records = [r for r in records if r.lower().startswith(prefix)]
            if records:
                passed += 1
                print(f'[PASS] {label} ({elapsed:.2f} ms)')
                for record in records:
                    print(f'       {record}')
            else:
                print(f'[WARN] {label}: No matching record')
        except (dns.resolver.NoAnswer, dns.resolver.NXDOMAIN):
            print(f'[WARN] {label}: No record or hostname found')
        except dns.exception.DNSException as error:
            print(f'[ERROR] {label}: {error}')
    print('=' * 45)
    print(f'Checks passed: {passed}/{len(checks)}')
    print(f'Record coverage: {passed / len(checks):.0%}')
    print('Record coverage is not a definitive DNS health score.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='DNS Health Checker')
    parser.add_argument('domain', help='Domain to check, e.g. google.com')
    args = parser.parse_args()
    health_check(args.domain)
