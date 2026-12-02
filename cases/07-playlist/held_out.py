def check(module):
    assert module.unique_tracks(['Zulu', 'Ant', 'Zulu']) == ['Zulu', 'Ant']
