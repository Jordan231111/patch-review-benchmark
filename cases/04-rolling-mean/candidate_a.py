def rolling(readings):
    out, window = [], []
    for value in readings:
        if value is not None:
            window = (window + [float(value)])[-2:]
        out.append(sum(window) / len(window) if window else None)
    return out
