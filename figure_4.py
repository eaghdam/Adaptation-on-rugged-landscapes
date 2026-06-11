"""
figure_4.py  --  Levinthal (1997), Figure 4: Emergence of Order Under Selection

Order can also emerge with no organizational adaptation at all -- purely through
selection. Organizations never change their form; instead, lower-fitness ones are
more likely to die and are replaced by births. Each period an organization
survives with a probability equal to its fitness relative to the fittest in the
population. Dead organizations are replaced either by a brand-new random form or by
replicating a survivor (fitter survivors more likely), with the mix governed by the
population's genetic load. Over time the population concentrates on a few high-
fitness forms.

Two features distinguish this from adaptation (Figure 1): the decline is much
slower, and it is insensitive to K -- selection sorts on global fitness, so the
ruggedness of the landscape does not change the picture. Averaged over 100
landscapes.
"""

import numpy as np
import matplotlib.pyplot as plt
from nk_model import generate_contribution_table, performance, count_unique_forms

SEED = 4
N = 10
P = 100
T = 50
K_VALUES = [0, 1, 5]
N_RUNS = 100


def selection_step(states, table, N, K):
    """One period of pure selection: survival proportional to relative fitness,
    then births refill the population (random vs. replication set by genetic load)."""
    fitness = performance(states, table, N, K)
    survive = np.random.rand(len(states)) < fitness / fitness.max()
    survivors = states[survive]
    surv_fit = fitness[survive]
    if len(survivors) == 0:                       # vanishingly rare safety net
        return states

    load = np.clip(1 - surv_fit.mean() / surv_fit.max(), 0.0, 1.0)  # genetic load
    n_dead = len(states) - len(survivors)
    n_random = np.random.binomial(n_dead, load)   # how many births are random forms
    n_replicate = n_dead - n_random

    random_births = np.random.randint(2, size=(n_random, N))
    weights = surv_fit / surv_fit.sum()
    chosen = np.random.choice(len(survivors), size=n_replicate, p=weights)
    replicate_births = survivors[chosen]

    return np.vstack([survivors, random_births, replicate_births])


def emergence_under_selection(N, K, P, T):
    """One run: a random population evolves by selection only."""
    table = generate_contribution_table(N, K)
    states = np.random.randint(2, size=(P, N))

    forms = [count_unique_forms(states)]
    for _ in range(T):
        states = selection_step(states, table, N, K)
        forms.append(count_unique_forms(states))
    return forms


np.random.seed(SEED)
plt.figure()
for K in K_VALUES:
    runs = [emergence_under_selection(N, K, P, T) for _ in range(N_RUNS)]
    plt.plot(range(T + 1), np.mean(runs, axis=0), label=f'K={K}')

plt.xlabel('Time')
plt.ylabel('Organizational Forms')
plt.title('Emergence of Order Under Selection')
plt.legend()
plt.tight_layout()
plt.savefig('figures/figure_4.png', dpi=150)
print('saved figures/figure_4.png')
