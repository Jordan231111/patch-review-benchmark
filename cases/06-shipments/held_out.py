def check(module):
    assert module.received([('A', 2), ('A', 3), ('B', 1)]) == {'A': 5, 'B': 1}
