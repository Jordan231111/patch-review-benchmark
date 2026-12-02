def check(module):
    assert module.rolling([2, 8, None, 10]) == [2, 5, 5, 9]
