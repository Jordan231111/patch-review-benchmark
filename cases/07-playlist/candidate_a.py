def unique_tracks(titles):
    return list(dict.fromkeys(title.strip() for title in titles))
