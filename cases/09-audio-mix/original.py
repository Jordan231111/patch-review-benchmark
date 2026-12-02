def downmix(frames):
    return [(left + right) / 2 for left, right in frames]
