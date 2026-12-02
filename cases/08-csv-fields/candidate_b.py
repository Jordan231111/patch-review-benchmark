import csv

def fields(record):
    return next(csv.reader([record]))
