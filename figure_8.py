"""
figure_8.py  --  Levinthal (1997), Figure 8: Variation in Landscapes
                 (Number of Local Peaks)

For each value of K we build 100 landscapes and count, exhaustively, the number of
local optima in each. The plot shows the mean number of peaks together with a band
one standard deviation above and below. Two things matter: the mean climbs steeply
with K (more ruggedness, more peaks -- this is what makes the surviving diversity in
Figure 1 grow with K), and the band stays tight, meaning any single landscape is
fairly representative of its K -- which is what justifies averaging the other
figures over a sample of landscapes.

K runs from 0 to 8; the original paper stopped at 8 only because of a 1990s memory
limit, and the same cap is kept here for a direct comparison.
"""

import numpy as np
import matplotlib.pyplot as plt
from nk_model import generate_contribution_table, count_local_optima

SEED = 8
N = 10
N_LANDSCAPES = 100
K_VALUES = list(range(9))      # K = 0 .. 8


np.random.seed(SEED)
mean_peaks, lower, upper = [], [], []
for K in K_VALUES:
    counts = [count_local_optima(generate_contribution_table(N, K), N, K)
              for _ in range(N_LANDSCAPES)]
    m, s = np.mean(counts), np.std(counts)
    mean_peaks.append(m)
    lower.append(m - s)
    upper.append(m + s)

plt.figure()
plt.plot(K_VALUES, mean_peaks, marker='o', label='Mean')
plt.plot(K_VALUES, lower, linestyle='--', label='Mean − Std. Deviation')
plt.plot(K_VALUES, upper, linestyle='--', label='Mean + Std. Deviation')
plt.xlabel('K Values')
plt.ylabel('Number of Peaks')
plt.title('Variation in Landscapes (Number of Local Peaks)')
plt.legend()
plt.tight_layout()
plt.savefig('figures/figure_8.png', dpi=150)
print('saved figures/figure_8.png')
