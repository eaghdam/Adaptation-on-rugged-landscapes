"""
figure_1.py  --  Levinthal (1997), Figure 1: Emergence of Order (Local Adaptation)

A population of organizations is scattered at random over the landscape and then
each one does local search only -- no long jumps, no selection. We track the number
of distinct organizational forms over time. It starts near 95 (a random population
of 100 is almost all distinct) and falls fast as organizations climb to local
optima and stop. Where it settles depends on ruggedness: on a smooth landscape
(K = 0) every organization walks to the single peak, so diversity collapses to one
form; on rugged landscapes (K = 1, K = 5) there are many local optima, so the
curve asymptotes at a higher number of surviving forms.

Averaged over 100 landscapes, as in the paper.
"""

import numpy as np
import matplotlib.pyplot as plt
from nk_model import (generate_contribution_table, performance,
                      local_search_step, count_unique_forms)

SEED = 1
N = 10
P = 100
T = 50
K_VALUES = [0, 1, 5]
N_RUNS = 100


def emergence_of_order(N, K, P, T):
    """One run: P organizations do local search on a fresh landscape. Returns the
    number of distinct forms at each time step."""
    table = generate_contribution_table(N, K)
    states = np.random.randint(2, size=(P, N))
    fitness = performance(states, table, N, K)

    forms = [count_unique_forms(states)]
    for _ in range(T):
        states, fitness = local_search_step(states, fitness, table, N, K)
        forms.append(count_unique_forms(states))
    return forms


np.random.seed(SEED)
plt.figure()
for K in K_VALUES:
    runs = [emergence_of_order(N, K, P, T) for _ in range(N_RUNS)]
    plt.plot(range(T + 1), np.mean(runs, axis=0), label=f'K={K}')

plt.xlabel('Time')
plt.ylabel('Organizational Forms')
plt.title('Emergence of Order (Local Adaptation)')
plt.legend()
plt.tight_layout()
plt.savefig('figures/figure_1.png', dpi=150)
print('saved figures/figure_1.png')
