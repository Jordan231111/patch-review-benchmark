def check(module):
    assert module.downmix([(3,), (2, 4)]) == [3, 3]
