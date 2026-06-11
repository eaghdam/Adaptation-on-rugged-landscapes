"""
figure_2.py  --  Levinthal (1997), Figure 2: Distribution of Organizational Forms
                 (Local Adaptation, K = 1)

This one is a single arbitrary landscape, not an average. We let a population do
local search until everyone has reached a local optimum, then count how many
organizations sit at each fitness value. Because higher peaks tend to have broader
basins of attraction, more organizations end up on the fitter peaks -- so order
emerges (the population concentrates on a few forms) and the frequency of a form
lines up with its fitness, even with no selection pressure at all.
"""

import numpy as np
import matplotlib.pyplot as plt
from nk_model import generate_contribution_table, performance, local_search_step

SEED = 3
N = 10
K = 1
P = 100
T = 50            # long enough for every organization to reach a local optimum


np.random.seed(SEED)
table = generate_contribution_table(N, K)              # one fixed landscape
states = np.random.randint(2, size=(P, N))
fitness = performance(states, table, N, K)
for _ in range(T):
    states, fitness = local_search_step(states, fitness, table, N, K)

# tabulate the settled population by fitness value
final_fitness = performance(states, table, N, K)
values, counts = np.unique(np.round(final_fitness, 2), return_counts=True)

plt.figure()
plt.bar(values, counts, width=0.008, edgecolor='black', hatch='xx', alpha=0.8)
plt.xlabel('Fitness')
plt.ylabel('Number of Organizations')
plt.title('Distribution of Organizational Forms (Local Adaptation, K = 1)')
plt.tight_layout()
plt.savefig('figures/figure_2.png', dpi=150)
print('saved figures/figure_2.png')
