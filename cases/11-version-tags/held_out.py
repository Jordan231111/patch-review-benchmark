def check(module):
    assert module.latest(['1.9', '1.10']) == '1.10'
