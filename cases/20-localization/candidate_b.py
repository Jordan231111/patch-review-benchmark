def label(translations, tag):
    base = tag.split('-', 1)[0]
    return translations.get(tag, translations.get(base, translations['en']))
