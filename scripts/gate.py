"""Release gate: fail the build when a Trivy JSON report has too many serious findings.

Usage: python scripts/gate.py trivy-report.json [--max-critical 0] [--max-high 5]
"""
import argparse
import json
import sys


def count(report: dict) -> dict:
    totals = {"CRITICAL": 0, "HIGH": 0}
    for result in report.get("Results", []):
        for vuln in result.get("Vulnerabilities") or []:
            sev = vuln.get("Severity")
            if sev in totals:
                totals[sev] += 1
    return totals


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("report")
    ap.add_argument("--max-critical", type=int, default=0)
    ap.add_argument("--max-high", type=int, default=5)
    args = ap.parse_args()
    with open(args.report) as fh:
        totals = count(json.load(fh))
    print(f"Critical: {totals['CRITICAL']} (max {args.max_critical}), High: {totals['HIGH']} (max {args.max_high})")
    if totals["CRITICAL"] > args.max_critical or totals["HIGH"] > args.max_high:
        print("GATE FAILED: too many serious vulnerabilities")
        return 1
    print("GATE PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
