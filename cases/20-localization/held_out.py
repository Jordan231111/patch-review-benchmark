def check(module):
    translations = {'en': 'Color', 'en-GB': 'Colour'}
    assert module.label(translations, 'en-GB') == 'Colour'
