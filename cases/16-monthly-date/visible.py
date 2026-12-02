def check(module):
    from datetime import date
    assert module.next_date(date(2024, 1, 31)) == date(2024, 2, 29)
