#!/usr/bin/env python3
"""SIMULATION. One Haar step on a numeric state vector. Not a world model of a physical world."""
import argparse

def haar(values):
    if len(values) < 2 or len(values) % 2:
        raise SystemExit("need an even-length list of numbers, at least 2")
    approx = [(values[i] + values[i + 1]) / 2 for i in range(0, len(values), 2)]
    detail = [(values[i] - values[i + 1]) / 2 for i in range(0, len(values), 2)]
    return approx, detail

def main():
    p = argparse.ArgumentParser(description="SIMULATION: Haar step on a state vector. Not a world model.")
    p.add_argument("state", help="comma-separated numbers, even count, e.g. 1,3,2,0")
    args = p.parse_args()
    values = [float(x) for x in args.state.split(",") if x.strip()]
    approx, detail = haar(values)
    print("SIMULATION wavelet-worldmodel")
    print("source: https://github.com/AadiPapp/tenqua")
    print("approx", approx)
    print("detail", detail)

if __name__ == "__main__":
    main()
