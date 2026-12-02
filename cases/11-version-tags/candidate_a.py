def latest(tags):
    return max(tags, key=lambda tag: tag.removeprefix('v').split('.'))
