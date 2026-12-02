def check(module):
    assert module.responses(['', 'red', None]) == ['red']
