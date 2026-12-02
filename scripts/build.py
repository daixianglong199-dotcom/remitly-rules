#!/usr/bin/env python3
"""Generate client rule sets from the audited entries and check their consistency."""

import argparse
import csv
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
AUDIT = ROOT / "audit/Domain-Audit.csv"
LABEL = r"[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?"
HOST = re.compile(rf"(?=.{{1,253}}$)(?:{LABEL}\.)+{LABEL}")
KINDS = {"DOMAIN", "DOMAIN-SUFFIX"}
ELIGIBLE = {"included", "covered"}


def matches(rule, host):
    kind, name = rule
    return host == name or (kind == "DOMAIN-SUFFIX" and host.endswith("." + name))


def collect_rules(rows):
    candidates = set()
    for row in rows:
        host = row["domain"]
        kind = row["rule_kind"]
        decision = row["decision"]
        if not HOST.fullmatch(host) or host.rsplit(".", 1)[1].isdigit():
            raise ValueError(f"Invalid hostname: {host}")
        if decision not in ELIGIBLE:
            if decision not in {"excluded", "unconfirmed"} or kind:
                raise ValueError(f"Invalid audit decision or rule type: {host}")
            continue
        if kind not in KINDS or row["affiliation"] not in {"first-party", "dedicated-tenant"}:
            raise ValueError(f"Rule needs a valid kind and confirmed affiliation: {host}")
        if row["affiliation"] == "dedicated-tenant" and kind != "DOMAIN":
            raise ValueError(f"Hosted tenant requires exact matching: {host}")
        if not row["source_ids"] or not row["decision_basis"]:
            raise ValueError(f"Rule needs source evidence: {host}")
        candidates.add((kind, host))

    rules = {
        rule
        for rule in candidates
        if not any(
            other != rule and other[0] == "DOMAIN-SUFFIX" and matches(other, rule[1])
            for other in candidates
        )
    }
    for row in rows:
        host, kind = row["domain"], row["rule_kind"]
        matched = any(matches(rule, host) for rule in rules)
        expected = "included" if (kind, host) in rules else "covered" if matched else None
        if expected != (row["decision"] if row["decision"] in ELIGIBLE else None):
            raise ValueError(f"Audit decision does not match generated rules: {host}")
    if not rules:
        raise ValueError("The rule set is empty")
    return sorted(rules, key=lambda rule: (rule[0] != "DOMAIN-SUFFIX", rule[1]))


def render(rules):
    lines = [f"{kind},{domain}" for kind, domain in rules]
    text = "\n".join(lines) + "\n"
    yaml = "payload:\n" + "".join(f"  - '{line}'\n" for line in lines)
    return {
        "Remitly.list": text,
        "Loon/Remitly.list": text,
        "Surge/Remitly.list": text,
        "Clash/Remitly.yaml": yaml,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Verify the published files")
    args = parser.parse_args()
    with AUDIT.open(encoding="utf-8", newline="") as audit:
        rules = collect_rules(list(csv.DictReader(audit)))

    mismatches = []
    for relative, content in render(rules).items():
        path = ROOT / relative
        expected = content.encode("utf-8")
        if args.check:
            if not path.is_file() or path.read_bytes() != expected:
                mismatches.append(relative)
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(expected)
    if mismatches:
        parser.exit(1, "Generated files differ: " + ", ".join(mismatches) + "\n")
    action = "Verified" if args.check else "Generated"
    print(f"{action} four UTF-8 rule files with {len(rules)} identical rules.")


if __name__ == "__main__":
    main()
