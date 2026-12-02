from calendar import monthrange

def next_date(current):
    month = current.month % 12 + 1
    day = min(current.day, monthrange(current.year, month)[1])
    return current.replace(month=month, day=day)
