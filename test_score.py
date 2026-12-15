#!/usr/bin/env python3
import sys
from score import calc_score

assert calc_score(10, 5) == 25, f"Expected 25, got {calc_score(10, 5)}"
assert calc_score(0, 8) == 8, f"Expected 8, got {calc_score(0, 8)}"
print("ALL TESTS PASSED")
sys.exit(0)
