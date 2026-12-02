def reserve(seats, size):
    if size == 0:
        raise ValueError('empty reservation')
    return seats[size:]
