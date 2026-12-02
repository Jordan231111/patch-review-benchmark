from calendar import monthrange

def next_date(current):
    year = current.year + (current.month == 12)
    month = current.month % 12 + 1
    day = min(current.day, monthrange(year, month)[1])
    return current.replace(year=year, month=month, day=day)
