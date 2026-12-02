def fit(size, limit):
    width, height = size
    ratio = min(1, limit / width, limit / height)
    return int(width * ratio), int(height * ratio)
