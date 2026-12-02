def seconds(text):
    if text.endswith('ms'):
        return float(text[:-2]) / 1000
    return float(text.removesuffix('s'))
