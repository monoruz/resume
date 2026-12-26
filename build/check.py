#!/usr/bin/env python3
"""Validate data/master.md. Run after every edit to the master file.

The parser in build/master.py rejects duplicate headings and fields and any line
it does not recognise, so a bad edit fails here instead of dropping a record.
"""
import sys

import master

try:
    d = master.load(sys.argv[1] if len(sys.argv) > 1 else master.PATH)
except ValueError as e:
    sys.exit(f"INVALID: {e}")
problems, unverified, needs_metric = [], [], []

for r in d.get('experience', []) + d.get('projects', []):
    label = r.get('id') or r.get('company') or r.get('name') or '<unnamed>'
    if not r.get('id'):
        problems.append(f"{label}: missing id")
    if not (r.get('bullets') or []):
        problems.append(f"{label}: no bullets")
    for b in r.get('bullets') or []:
        if not b.get('text'):
            problems.append(f"{label}: bullet with no text")
        if not b.get('tags'):
            problems.append(f"{label}: untagged bullet — {str(b.get('text'))[:50]}")
        if b.get('verify'):
            unverified.append(f"{label}: {str(b.get('text'))[:60]}")
        if b.get('needs_metric'):
            needs_metric.append(f"{label}: {b['needs_metric']}")

current = [r for r in d.get('experience', []) if str(r.get('end', '')).lower() == 'present']

roles = len(d.get('experience', []))
bullets = sum(len(r.get('bullets') or []) for r in d.get('experience', []) + d.get('projects', []))
skills = sum(len(v) for v in (d.get('skills') or {}).values())
print(f"OK  {roles} roles · {len(d.get('projects', []))} projects · {bullets} bullets · "
      f"{skills} skills · {len(d.get('open_questions', []))} open questions")

if unverified:
    print(f"\nverify:true — NOT renderable until confirmed ({len(unverified)}):")
    for u in unverified:
        print(f"  - {u}")

if needs_metric:
    print(f"\nneeds_metric — renderable, but a number would strengthen it ({len(needs_metric)}):")
    for n in needs_metric:
        print(f"  - {n}")

if len(current) > 1:
    print(f"\nconcurrent 'Present' roles ({len(current)}) — confirm before rendering:")
    for r in current:
        print(f"  - {r['company']}: {r['title']} ({r['start']}-)")

if problems:
    print(f"\nPROBLEMS ({len(problems)}):")
    for p in problems:
        print(f"  - {p}")
    sys.exit(1)
