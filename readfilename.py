import sys

if len(sys.argv) < 2:
    print("Usage: python program.py filename")
    sys.exit()

filename = sys.argv[1]

with open(filename, "r") as f:
    print(f.read())
