def check(module):
    seats = ['1A', '1B', '2A']
    assert module.reserve(seats, 1) == ['1B', '2A']
    assert seats == ['1A', '1B', '2A']
