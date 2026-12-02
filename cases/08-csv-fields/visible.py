def check(module):
    assert module.fields('P,"tea, black",6') == ['P', 'tea, black', '6']
