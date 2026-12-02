def check(module):
    assert module.minutes(540, 540) == 0
    assert module.minutes(540, 600) == 60
