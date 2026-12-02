from decimal import Decimal

def cents(text):
    return round(Decimal(text.replace(',', '')) * 100)
