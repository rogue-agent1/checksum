#!/usr/bin/env python3
"""Checksum calculator — CRC32, Adler32, Fletcher, Luhn, ISBN."""
import sys, struct

def crc32(data):
    if isinstance(data, str): data = data.encode()
    crc = 0xFFFFFFFF
    for b in data:
        crc ^= b
        for _ in range(8):
            if crc & 1: crc = (crc >> 1) ^ 0xEDB88320
            else: crc >>= 1
    return crc ^ 0xFFFFFFFF

def adler32(data):
    if isinstance(data, str): data = data.encode()
    a, b = 1, 0
    for byte in data:
        a = (a + byte) % 65521; b = (b + a) % 65521
    return (b << 16) | a

def fletcher16(data):
    if isinstance(data, str): data = data.encode()
    s1 = s2 = 0
    for b in data:
        s1 = (s1 + b) % 255; s2 = (s2 + s1) % 255
    return (s2 << 8) | s1

def luhn_check(number_str):
    digits = [int(d) for d in number_str if d.isdigit()]
    total = 0
    for i, d in enumerate(reversed(digits)):
        if i % 2 == 1: d *= 2; d = d - 9 if d > 9 else d
        total += d
    return total % 10 == 0

def isbn10_check(isbn):
    isbn = isbn.replace("-", "")
    if len(isbn) != 10: return False
    total = sum((10-i) * (10 if c == "X" else int(c)) for i, c in enumerate(isbn))
    return total % 11 == 0

def main():
    if len(sys.argv) < 2: print("Usage: checksum.py <demo|test>"); return
    if sys.argv[1] == "test":
        assert crc32(b"") == 0; assert crc32(b"hello") == crc32("hello")
        c1 = crc32("test"); assert isinstance(c1, int) and c1 > 0
        assert crc32("a") != crc32("b")
        a = adler32("hello"); assert a > 0
        assert adler32("") == 1  # initial a=1
        f = fletcher16("hello"); assert f > 0
        assert luhn_check("4532015112830366")  # valid CC
        assert not luhn_check("1234567890123456")
        assert isbn10_check("0-306-40615-2")
        assert not isbn10_check("0-306-40615-3")
        print("All tests passed!")
    else:
        data = sys.argv[2] if len(sys.argv) > 2 else "hello world"
        print(f"CRC32:  0x{crc32(data):08x}")
        print(f"Adler32: 0x{adler32(data):08x}")
        print(f"Fletcher16: 0x{fletcher16(data):04x}")

if __name__ == "__main__": main()
