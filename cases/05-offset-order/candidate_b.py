from datetime import datetime

def ordered(stamps):
    return sorted(stamps, key=lambda s: datetime.fromisoformat(s).replace(tzinfo=None))
