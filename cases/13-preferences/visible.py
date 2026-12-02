def check(module):
    assert module.preferences({'limit': 5}, {'limit': None}) == {'limit': 5}
