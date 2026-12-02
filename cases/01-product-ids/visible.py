def check(module):
    assert module.inventory([(17, 4)]) == {'17': 4}
