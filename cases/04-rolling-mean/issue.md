# Read text-formatted sensor readings

At each clock tick, report the mean of the latest two available observations, or None while none exist. The source now sends numeric strings as well as numbers. Missing readings still leave the observation window intact.
