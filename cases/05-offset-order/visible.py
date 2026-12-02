def check(module):
    stamps = ['2025-02-01T10:00:00.4Z', '2025-02-01T10:00:00.3Z']
    assert module.ordered(stamps) == stamps[::-1]
