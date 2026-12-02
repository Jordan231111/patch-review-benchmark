def check(module):
    assert module.latest(['v1.2', 'v1.3']) == 'v1.3'
