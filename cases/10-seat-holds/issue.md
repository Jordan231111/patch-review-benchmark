# Make empty reservations a no-op

reserve returns the free seats after a party requests a contiguous prefix of the list. A party size of zero now means no booking. Callers retain and reuse the input list. Sizes are nonnegative and within capacity.
