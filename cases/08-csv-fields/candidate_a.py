import csv

def fields(record):
    return [field for field in next(csv.reader([record])) if field]
