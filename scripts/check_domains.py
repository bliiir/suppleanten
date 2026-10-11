#!/usr/bin/env python3
"""Check domain availability via WHOIS. Usage: python check_domains.py"""

import time
import whois  # pip install python-whois  (or: uv add python-whois)

DOMAINS = [
    "alternate.com", "deputy.com", "standby.com", "proxy.com", "substitute.com",
    "secondchair.com", "thesecondchair.com", "understudy.com", "theunderstudy.com",
    "onstandby.com", "onthebench.com", "benchseat.com", "alternately.com",
    "thealternate.com", "standin.com", "thestandin.com", "reserveseat.com",
    "secondseat.com", "linchpin.com", "thelinchpin.com", "getlinchpin.com",
    "factotum.com", "quartermaster.com", "majordomo.com", "theglue.com",
    "glueguy.com", "righthand.com", "steward.com", "keystone.com", "shadow.com",
    "theghost.com", "notarius.com", "scrivener.com", "amanuensis.com",
    "registrar.com", "chancellor.com", "scribe.com",
]

DELAY = 2.0


def check(domain: str) -> str:
    """Return 'AVAILABLE', 'TAKEN', or 'ERROR: ...' for a domain."""
    try:
        w = whois.whois(domain)
    except whois.parser.PywhoisError:
        # Library raises this when no match is found -> available
        return "AVAILABLE"
    except Exception as e:  # network/parse hiccups
        return f"ERROR: {e}"

    # A registered domain has a creation date and/or registrar populated.
    if w.creation_date or w.registrar or w.domain_name:
        return "TAKEN"
    return "AVAILABLE"


def main() -> None:
    results: dict[str, str] = {}
    for i, domain in enumerate(DOMAINS, 1):
        status = check(domain)
        results[domain] = status
        print(f"[{i:2}/{len(DOMAINS)}] {domain:<22} {status}")
        if i < len(DOMAINS):
            time.sleep(DELAY)

    available = [d for d, s in results.items() if s == "AVAILABLE"]
    print("\n" + "=" * 40)
    print(f"AVAILABLE ({len(available)}):")
    for d in available:
        print(f"  {d}")


if __name__ == "__main__":
    main()
