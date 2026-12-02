from decimal import Decimal, ROUND_HALF_UP

def cents(text):
    amount = Decimal(text.replace(',', '')) * 100
    return int(amount.quantize(Decimal('1'), rounding=ROUND_HALF_UP))
