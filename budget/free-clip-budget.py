#!/usr/bin/env python3
"""Plan a limited free-clip pool across hero beats."""
import argparse
p=argparse.ArgumentParser(); p.add_argument("--clips",type=int,default=25)
p.add_argument("--retakes",type=int,default=5); a=p.parse_args()
hero=a.clips-a.retakes
print(f"Total free clips: {a.clips}")
print(f"Hero beats you can shoot: {hero}")
print(f"Reserved for retakes: {a.retakes}")
print("Tip: skip beats that repeat an earlier shot; spend clips on new story turns.")
