"""Estimates session length. Exercises sharing a superset label (e.g. 'A') alternate, resting once per round."""
import re

def _nums(s):
    return [float(x) for x in re.findall(r"\d+(?:\.\d+)?", s)]

def rest_sec(r):
    n = _nums(r)
    if not n:
        return 0
    v = sum(n[:2]) / len(n[:2])
    return v * 60 if "min" in r else v

def work_sec(reps):
    n = _nums(reps) or [10]
    v = sum(n[:2]) / len(n[:2])
    side = 2 if ("/ leg" in reps or "/ side" in reps or "/ arm" in reps) else 1
    if "sec" in reps or "min" in reps:
        t = v * (60 if "min" in reps else 1)
    elif "steps" in reps:
        t = v * 1.5
    elif "each" in reps:
        t = v * 2 * 3.5
    else:
        t = v * 3.5
    return t * side + 10  # + set-up

def sets_n(s):
    return sum(_nums(s)) or 1

def session_min(ex, warmup):
    total = warmup * 60
    i = 0
    while i < len(ex):
        e = ex[i]
        grp = e[6] if len(e) > 6 and e[6] else None
        block = [e]
        if grp:
            while i + len(block) < len(ex) and len(ex[i + len(block)]) > 6 and ex[i + len(block)][6] == grp:
                block.append(ex[i + len(block)])
        rounds = max(sets_n(b[1]) for b in block)
        work = sum(work_sec(b[2]) for b in block)
        # in a superset, the short gap between moves replaces most of the stated rest
        rest = rest_sec(block[-1][3]) + 15 * (len(block) - 1)  # rest after the round + walking between moves
        total += rounds * work + (rounds - 1) * rest + 60 + 30 * (len(block) - 1)  # set-up per block
        i += len(block)
    return round(total / 60)
