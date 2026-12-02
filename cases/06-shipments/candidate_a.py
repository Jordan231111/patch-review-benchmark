def received(rows):
    return {sku: qty for sku, qty in rows if sku}
