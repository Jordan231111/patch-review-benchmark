def fit(size, limit):
    width, height = size
    max_w, max_h = (limit, limit) if isinstance(limit, int) else limit
    ratio = min(1, max_w / width, max_h / height)
    return int(width * ratio), int(height * ratio)
