def check(module):
    assert module.received([('', 1), ('P', 5)]) == {'P': 5}
