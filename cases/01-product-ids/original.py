def inventory(rows):
    return {sku.strip(): stock for sku, stock in rows}
