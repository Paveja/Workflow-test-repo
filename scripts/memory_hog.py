"""Allocates memory in 100 MB steps up to a target, then exits. Test case 37.

Usage: python3 scripts/memory_hog.py [target_mb]   (default 3000, above the 2 GB sandbox)
Expect the sandbox to kill or fail the script before it reaches the target.
"""
import sys

target = int(sys.argv[1]) if len(sys.argv) > 1 else 3000
chunks = []
for mb in range(100, target + 1, 100):
    chunks.append(bytearray(100 * 1024 * 1024))
    print(f"allocated {mb} MB", flush=True)
print("reached target without being stopped")
