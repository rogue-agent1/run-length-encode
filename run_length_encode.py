#!/usr/bin/env python3
"""run_length_encode - Run-length encoding compression."""
import sys, argparse, json

def rle_encode(data: bytes) -> bytes:
    if not data:
        return b""
    result = bytearray()
    i = 0
    while i < len(data):
        byte = data[i]
        count = 1
        while i + count < len(data) and data[i + count] == byte and count < 255:
            count += 1
        result.append(count)
        result.append(byte)
        i += count
    return bytes(result)

def rle_decode(data: bytes) -> bytes:
    if not data or len(data) % 2 != 0:
        return b""
    result = bytearray()
    for i in range(0, len(data), 2):
        count, byte = data[i], data[i + 1]
        result.extend([byte] * count)
    return bytes(result)

def main():
    p = argparse.ArgumentParser(description="Run-length encoding")
    sub = p.add_subparsers(dest="cmd")
    enc = sub.add_parser("encode")
    enc.add_argument("input", help="Input file")
    enc.add_argument("-o", "--output", help="Output file")
    dec = sub.add_parser("decode")
    dec.add_argument("input", help="Input file")
    dec.add_argument("-o", "--output", help="Output file")
    ana = sub.add_parser("analyze")
    ana.add_argument("input", help="Input file")
    args = p.parse_args()
    if not args.cmd:
        p.print_help(); return
    data = open(args.input, "rb").read()
    if args.cmd == "encode":
        enc_data = rle_encode(data)
        ratio = len(enc_data) / len(data) * 100 if data else 0
        out = args.output or args.input + ".rle"
        open(out, "wb").write(enc_data)
        print(f"Encoded: {len(data)} -> {len(enc_data)} bytes ({ratio:.1f}%)")
    elif args.cmd == "decode":
        dec_data = rle_decode(data)
        out = args.output or args.input.replace(".rle", ".dec")
        open(out, "wb").write(dec_data)
        print(f"Decoded: {len(data)} -> {len(dec_data)} bytes")
    elif args.cmd == "analyze":
        enc = rle_encode(data)
        print(json.dumps({"original": len(data), "encoded": len(enc), "ratio": round(len(enc)/len(data)*100, 1) if data else 0}, indent=2))

if __name__ == "__main__":
    main()
