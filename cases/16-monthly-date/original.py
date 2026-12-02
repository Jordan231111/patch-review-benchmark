def next_date(current):
    year = current.year + (current.month == 12)
    month = current.month % 12 + 1
    return current.replace(year=year, month=month)
