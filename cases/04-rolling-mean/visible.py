def check(module):
    assert module.rolling(['2', '8', '10']) == [2, 5, 9]
