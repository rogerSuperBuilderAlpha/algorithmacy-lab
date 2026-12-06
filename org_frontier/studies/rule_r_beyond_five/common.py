"""Shared helpers for rule_r_beyond_five: the count-profile networks, the flip, rule R and the pre-registered sample."""
import random

SEED = 5101
N_ORBITS_FAIL, N_ORBITS_PASS = 12, 12
CORNERS = ["0000001", "0111111", "1000000", "1111110"]  # AND6, OR6, NOR6, NAND6 (two flip-orbits, always sampled)


def flip(p):
    """Reverse-complement of a profile h(0)..h(n): h'(c) = 1 - h(n - c) (every node's 0 and 1 swapped)."""
    return "".join("1" if c == "0" else "0" for c in p)[::-1]


def rule_r_binds(p):
    """Rule R for a count profile: some party is pivotal at the all-0 or at the all-1 party state, i.e. h(0) != h(1) or h(n-1) != h(n)."""
    return p[0] != p[1] or p[-2] != p[-1]


def profiles(n):
    """All non-constant count profiles for n parties (n + 1 outputs)."""
    return [format(i, f"0{n + 1}b") for i in range(1, 2 ** (n + 1) - 1)]


def orbits(n):
    seen, out = set(), []
    for p in profiles(n):
        if p in seen:
            continue
        seen.update({p, flip(p)})
        out.append(tuple(sorted({p, flip(p)})))
    return out


def sample_six():
    """Six-party sample closed under flip: the two corner orbits plus 10 random R-pass orbits and 12 random R-fail orbits (seed 5101)."""
    orb = orbits(6)
    corner = [o for o in orb if any(c in o for c in CORNERS)]
    fail = [o for o in orb if not rule_r_binds(o[0]) and o not in corner]
    pas = [o for o in orb if rule_r_binds(o[0]) and o not in corner]
    rng = random.Random(SEED)
    pick = corner + rng.sample(pas, N_ORBITS_PASS - len(corner)) + rng.sample(fail, N_ORBITS_FAIL)
    return sorted({p for o in pick for p in o})
