def check(module):
    assert module.inventory([('0017', 3), ('17', 4)]) == {'0017': 3, '17': 4}
