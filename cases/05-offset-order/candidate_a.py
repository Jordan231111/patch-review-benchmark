from datetime import datetime

def ordered(stamps):
    return sorted(stamps, key=datetime.fromisoformat)
