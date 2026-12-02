def check(module):
    assert module.unique_tracks([' Ant ', 'Ant', 'Bee']) == ['Ant', 'Bee']
