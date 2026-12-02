def label(translations, tag):
    base = tag.split('-', 1)[0]
    return translations.get(base, translations.get(tag, translations['en']))
