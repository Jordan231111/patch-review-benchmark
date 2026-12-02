def check(module):
    assert module.label({'en': 'File', 'es': 'Archivo'}, 'es-MX') == 'Archivo'
