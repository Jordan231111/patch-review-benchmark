def mean(scores, weights):
    pairs = [(s, w) for s, w in zip(scores, weights) if s is not None]
    return sum(s * w for s, w in pairs) / sum(w for _, w in pairs)
