#!/usr/bin/env python3
for letter in range(ord('a'), ord('z') + 1):
    if chr(letter) not in 'qe':
        print(chr(letter), end='')
print()