def inventory(rows):
    return {str(sku).strip(): stock for sku, stock in rows}
