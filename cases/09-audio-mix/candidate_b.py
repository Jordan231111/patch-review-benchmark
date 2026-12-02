def downmix(frames):
    return [sum(frame) // len(frame) for frame in frames]
