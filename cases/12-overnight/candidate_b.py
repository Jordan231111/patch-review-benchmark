def minutes(start, end):
    if end <= start:
        end += 1440
    return end - start
