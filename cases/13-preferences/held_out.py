def check(module):
    assert module.preferences({'limit': 5, 'sound': True}, {'limit': 0, 'sound': False}) == {'limit': 0, 'sound': False}
