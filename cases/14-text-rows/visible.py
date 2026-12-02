def check(module):
    assert module.rows('a\r\nb\r\n') == ['a', 'b']
