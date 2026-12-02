def check(module):
    assert module.rows('a\n\nb\n') == ['a', '', 'b']
