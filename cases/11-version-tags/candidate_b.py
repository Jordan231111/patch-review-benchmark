def latest(tags):
    return max(tags, key=lambda tag: tuple(map(int, tag.removeprefix('v').split('.'))))
