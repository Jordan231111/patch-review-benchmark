def mean(scores, weights):
    pairs = [(s, w) for s, w in zip(scores, weights) if s is not None]
    total = sum(w for _, w in pairs)
    return sum(s * w for s, w in pairs) / total if total else None
