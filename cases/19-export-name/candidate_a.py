from pathlib import Path

def export_name(name):
    return str(Path(name).with_suffix('.csv'))
