def check(module):
    assert module.export_name('sales.v2') == 'sales.v2.csv'
