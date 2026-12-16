#!/usr/bin/env python3

text = input("What you gotta say?\n")
while True:
    if text == "STOP":
        break
    print("I got that! Anything else?")
    text = input()
