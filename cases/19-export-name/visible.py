def check(module):
    assert module.export_name('sales.csv') == 'sales.csv'
