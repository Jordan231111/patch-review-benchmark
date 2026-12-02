from datetime import datetime

def ordered(stamps):
    return sorted(stamps, key=lambda s: datetime.strptime(s, '%Y-%m-%dT%H:%M:%S%z'))
