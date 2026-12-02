def rows(text):
    normalized = text.replace('\r\n', '\n')
    return normalized.removesuffix('\n').split('\n')
