#!/usr/bin/env python3
import sys
import csv

reader = csv.reader(sys.stdin) #ligne = ...00000

for row in reader:
    if not row or row[0] == "event_id":
        continue
    if len(row) != 5: #te7seb 3dd 3anaser 
        continue

    event_id, student_id, event_type, department, event_time = row

    if event_type.strip() == "check-in": #check
        print(f"{department.strip()}\t1")