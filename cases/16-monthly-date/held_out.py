def check(module):
    from datetime import date
    assert module.next_date(date(2024, 12, 12)) == date(2025, 1, 12)
