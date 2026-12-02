def seconds(text):
    if text.endswith('ms'):
        return float(text[:-2]) / 1000
    return int(float(text.removesuffix('s')))
