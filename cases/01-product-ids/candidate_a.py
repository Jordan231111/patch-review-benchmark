def inventory(rows):
    return {str(int(sku)): stock for sku, stock in rows}
