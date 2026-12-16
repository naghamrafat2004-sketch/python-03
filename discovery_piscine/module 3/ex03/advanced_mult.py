#!/usr/bin/env python3

table = 0

while table <= 10:
    line = f"Table of {table}:"
    mult = 0
    while mult <= 10:
        line += f" {table * mult}"
        mult += 1
    print(line)
    table += 1