def check(module):
    assert module.responses([0, False, 'blue']) == [0, False, 'blue']
