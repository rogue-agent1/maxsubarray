#!/usr/bin/env python3
"""Maximum subarray sum (Kadane's algorithm)."""
import sys
nums = [int(x) for x in (sys.argv[1:] or sys.stdin.read().split())]
best = cur = nums[0]; start = end = s = 0
for i in range(1, len(nums)):
    if nums[i] > cur + nums[i]: cur = nums[i]; s = i
    else: cur += nums[i]
    if cur > best: best = cur; start, end = s, i
print(f"Max sum: {best}\nSubarray [{start}:{end+1}]: {nums[start:end+1]}")
