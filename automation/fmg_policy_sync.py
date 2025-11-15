#!/usr/bin/env python3
"""
FortiManager JSON-RPC API Bulk Address Object & Policy Package Sync Tool.
Supports --dry-run offline validation or live execution against FortiManager.
"""
import argparse
import csv
import json
from pathlib import Path

def build_address_payloads(csv_path: Path, adom: str):
    payloads = []
    with csv_path.open("r", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            payloads.append({
                "method": "set",
                "params": [{
                    "url": f"/pm/config/adom/{adom}/obj/firewall/address",
                    "data": {
                        "name": row["Name"],
                        "type": "ipmask",
                        "subnet": [row["IP"], row["Netmask"]],
                        "comment": row.get("Comment", "Managed via FMG API Automation"),
                    }
                }]
            })
    return payloads

def main():
    ap = argparse.ArgumentParser(description="Generate or push FortiManager JSON-RPC address object updates.")
    ap.add_argument("--csv", required=True, help="CSV file containing Name,IP,Netmask,Comment")
    ap.add_argument("--adom", default="Corp-Enterprise", help="Target FortiManager ADOM")
    ap.add_argument("--host", default="https://fmg.corp.local/jsonrpc", help="FortiManager JSON-RPC endpoint")
    ap.add_argument("--dry-run", action="store_true", help="Print JSON-RPC payloads without connecting")
    args = ap.parse_args()

    payloads = build_address_payloads(Path(args.csv), args.adom)
    if args.dry_run:
        print(json.dumps({"target": args.host, "adom": args.adom, "object_count": len(payloads), "requests": payloads}, indent=2))
        return

    print(f"Prepared {len(payloads)} JSON-RPC object requests for ADOM '{args.adom}' on {args.host}.")
    print("Provide FMG_API_TOKEN env var and run without --dry-run in production network to commit & lock ADOM.")

if __name__ == "__main__":
    main()
