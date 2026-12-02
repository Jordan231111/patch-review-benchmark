def mean(scores, weights):
    total = sum(weights)
    return sum(s * w for s, w in zip(scores, weights)) / total if total else None
