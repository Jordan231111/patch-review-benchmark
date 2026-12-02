def check(module):
    stamps = ['2025-02-01T09:00:00+00:00', '2025-02-01T10:00:00+02:00']
    assert module.ordered(stamps) == stamps[::-1]
