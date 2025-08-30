import numpy as np
from scipy import stats

jumlah_kucing = np.array([3, 2, 1, 1, 2, 3, 2, 1, 0, 2])
mode_jumlah_kucing = stats.mode(jumlah_kucing)[0]
print(f"mean : {jumlah_kucing.mean()}")
print(f"median : {np.median(jumlah_kucing)}")
print(f"mode : {mode_jumlah_kucing}")