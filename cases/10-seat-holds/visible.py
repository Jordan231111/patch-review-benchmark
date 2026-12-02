def check(module):
    assert module.reserve(['1A', '1B'], 0) == ['1A', '1B']
