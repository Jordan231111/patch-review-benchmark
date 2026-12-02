def received(rows):
    totals = {}
    for sku, qty in rows:
        if sku:
            totals[sku] = totals.get(sku, 0) + qty
    return totals
