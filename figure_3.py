"""
figure_3.py  --  Levinthal (1997), Figure 3: Radiation of Forms Under Adaptation

The mirror image of Figure 1. Instead of starting from maximal diversity, every
organization starts as the SAME arbitrary form (zero diversity), and now both
search modes are switched on: local adaptation AND long jumps. In the first few
periods roughly half the organizations find an attractive long jump and scatter
to distinct forms -- an explosive "radiation" of diversity. After that, local
adaptation takes over and the number of distinct forms falls back down toward the
set of local optima. Only K = 1 and K = 5 are shown (with K = 0 there is a single
peak, so no lasting diversity emerges).

Averaged over 100 landscapes.
"""

import numpy as np
import matplotlib.pyplot as plt
from nk_model import (generate_contribution_table, performance,
                      local_search_step, long_jump_step, count_unique_forms)

SEED = 2
N = 10
P = 100
T = 50
K_VALUES = [1, 5]
N_RUNS = 100


def radiation_of_forms(N, K, P, T):
    """One run: all organizations start identical, then each period attempt a long
    jump and a local-search step. Returns distinct forms at each time step."""
    table = generate_contribution_table(N, K)
    start = np.random.randint(2, size=N)                 # one shared starting form
    states = np.tile(start, (P, 1))
    fitness = performance(states, table, N, K)

    forms = [count_unique_forms(states)]
    for _ in range(T):
        states, fitness = long_jump_step(states, fitness, table, N, K)
        states, fitness = local_search_step(states, fitness, table, N, K)
        forms.append(count_unique_forms(states))
    return forms


np.random.seed(SEED)
plt.figure()
for K in K_VALUES:
    runs = [radiation_of_forms(N, K, P, T) for _ in range(N_RUNS)]
    plt.plot(range(T + 1), np.mean(runs, axis=0), label=f'K={K}')

plt.xlabel('Time')
plt.ylabel('Organizational Forms')
plt.title('Radiation of Forms Under Adaptation')
plt.legend()
plt.tight_layout()
plt.savefig('figures/figure_3.png', dpi=150)
print('saved figures/figure_3.png')
