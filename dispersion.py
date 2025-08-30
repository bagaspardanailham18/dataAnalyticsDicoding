import numpy as np
import pandas as pd

# Range (Difference between the max and min)
jumlah_kucing = np.array([3, 2, 1, 1, 2, 3, 2, 1, 0, 2])
range = jumlah_kucing.max() - jumlah_kucing.min()
print(range)

# Interquartile Range (Difference between the Q1 and Q3)
iqr = np.percentile(jumlah_kucing, 75) - np.percentile(jumlah_kucing, 25)
print(iqr)

# Variance
jumlah_kucing_series = pd.Series(jumlah_kucing)
print(jumlah_kucing_series.var())

# Standard Deviation
print(jumlah_kucing_series.std())