"""Exact absorbing recursion under a two-point null."""
from fractions import Fraction as F

def crossing(up, down, horizon):
    mass = {0: F(1)}
    for t in range(1, horizon + 1):
        nxt = {}
        for k, probability in mass.items():
            for losses, weight in ((k+1, F(4,5)), (k, F(1,5))):
                if up**losses * down**(t-losses) < 20:
                    nxt[losses] = nxt.get(losses, 0) + probability * weight
        mass = nxt
    return 1 - sum(mass.values())

if __name__ == "__main__":
    fixed = crossing(F(49,40), F(1,10), 100)
    adaptive = crossing(F(3,2), F(1,10), 100)
    assert fixed <= F(1,20) < adaptive
    print(f"100-step crossing probability, fixed {float(fixed):.6f}, retrospective {float(adaptive):.6f}")
