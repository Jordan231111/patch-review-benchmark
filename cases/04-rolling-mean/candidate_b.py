def rolling(readings):
    out, window = [], []
    for value in readings:
        window = (window + [value])[-2:]
        observed = [float(v) for v in window if v is not None]
        out.append(sum(observed) / len(observed) if observed else None)
    return out
