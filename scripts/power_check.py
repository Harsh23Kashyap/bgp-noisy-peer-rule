"""Discriminating-power check for the noisy-peer rule: flag a peer if stuck >= 3 and stuck rate >= min_rate at 90 minutes."""
import json
import math
import sys

NOISY_RATES = (0.0991, 0.0906, 0.07)   # Table 5 of the paper, 90-minute column (third peer: 7%)
NORMAL_RATE = 0.0158                   # paper's average for other peers (Section 3.2, 2017 to 2018 RIS beacons)
OTHER_PEERS = 120                      # conservative: one rrc25 file in stage 3 showed 52 beacon peers


def binom_cdf(k, n, p):
    return sum(math.comb(n, i) * p**i * (1 - p)**(n - i) for i in range(0, k + 1))


def flagged_prob(n, p, min_rate=0.05, min_stuck=3):
    k_min = max(min_stuck, math.ceil(min_rate * n))
    return 1 - binom_cdf(k_min - 1, n, p)


rows = []
for min_rate in (0.05, 0.045, 0.04):
    for n in (96, 192, 288, 384):
        miss_any = 1 - math.prod(flagged_prob(n, p, min_rate) for p in NOISY_RATES)
        false_flags = OTHER_PEERS * flagged_prob(n, NORMAL_RATE, min_rate)
        rows.append({"min_rate": min_rate, "announcements": n, "p_miss_any_noisy": round(miss_any, 4),
                     "expected_false_flags": round(false_flags, 4)})
json.dump(rows, sys.stdout, indent=1)
print()
