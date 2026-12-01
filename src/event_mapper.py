#!/usr/bin/env python3
import sys
import csv

reader = csv.reader(sys.stdin)

for row in reader:
    if not row or row[0] == "event_id" or len(row) != 5:
        continue

    event_type = row[2].strip()

    if event_type:
        print(f"{event_type}\t1")
