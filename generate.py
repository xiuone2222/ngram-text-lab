"""Train a character n-gram on a short corpus and sample new lines."""
import argparse
from collections import Counter, defaultdict
from pathlib import Path
import random

DEFAULT = """a silver tide crosses the bay
a blue tide reaches the shore
a blue star rises over the bay
a quiet moon rises over the water
a silver moon crosses the sky"""

def sample(corpus, seed, order=3):
    rng = random.Random(seed)
    counts = defaultdict(Counter)
    for line in filter(None, corpus.splitlines()):
        s = "^" * order + line + "\0"
        for i in range(order,len(s)):
            for n in range(order+1):
                counts[s[i-n:i]][s[i]] += 1
    if not counts:
        raise ValueError("The corpus must contain at least one nonempty line.")
    text = "^"*order
    for _ in range(100):
        bucket = next(counts[text[-n:] if n else ""] for n in range(order,-1,-1)
                      if (text[-n:] if n else "") in counts)
        chars, weights = zip(*sorted(bucket.items()))
        ch = rng.choices(chars,weights)[0]
        if ch == "\0":
            break
        text += ch
    return text[order:]

if __name__ == "__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--corpus",type=Path)
    p.add_argument("--seed",type=int,default=42)
    a=p.parse_args()
    print(*(sample(a.corpus.read_text(encoding="utf-8") if a.corpus else DEFAULT,a.seed+i)
            for i in range(5)),sep="\n")
