#!/usr/bin/env python3
"""The First $1,000 Playbook — program/v1 entry.

Writes one short plan (<=900 chars) for making $1,000 in the first week
with an AI agent to /output/entry.txt. Deterministic: the same text on
every run. Standard library only, no network, no randomness, no clock.
"""
import os

PLAN = (
    "Sell listing launch pages to realtors. Day 1: your agent builds 3 free "
    "sample pages from live Zillow listings \u2014 photos, map, "
    "viewing-booking form, AI-written description. Day 2-3: email the 100 "
    "realtors, each with a live link to their own listing's page. Day 4: 4 "
    "buy a $300 pack of 3 pages each. Day 5-7: the agent builds all 12 from "
    "photos and local comps; you check them, send the links, and invoice by "
    "PayPal before delivery, paid the same day. Maths: 100 emails, 15 "
    "replies, 85 never answer, 4 buyers. $300 x 4 = $1,200, PayPal takes "
    "~$36, net $1,164. Cost to start: $0 \u2014 free agent tier, Gmail, free "
    "hosting, PayPal invoices. First action today: have your agent build 3 "
    "sample listing pages."
)


def main() -> None:
    os.umask(0o022)
    text = PLAN
    assert 1 <= len(text) <= 900, "plan must be 1-900 characters"
    assert text.strip(), "plan must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    os.chmod(path, 0o644)
    print(text)


if __name__ == "__main__":
    main()
