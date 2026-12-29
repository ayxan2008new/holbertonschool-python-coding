#!/usr/bin/python3
for i in range(99):
    s = str(i)
    if len(s) < 2:
        s = "0" + s
    print(s, end=", ")
print(99)
