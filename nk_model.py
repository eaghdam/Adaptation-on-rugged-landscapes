"""
nk_model.py
-----------
The NK-landscape machinery shared by every figure, following Levinthal (1997).

An organization is a string of N attributes, each 0 or 1. Its fitness is the
average of N contributions, and contribution i depends on attribute i plus K
other attributes (here the K following attributes, wrapping around). The random
contribution tables are drawn once and then fixed, so the landscape is stable;
organizations move over it. K sets the ruggedness: K = 0 is a single smooth peak,
larger K breaks the surface into many local optima.

Two modes of change are modeled, exactly as in the paper:
  * local search  -- look at the N one-attribute-different neighbours and move to
                     the first one that is strictly fitter ("hill climbing")
  * long jump     -- draw a completely new random form and adopt it only if fitter
                     ("reorientation" / distant search)

Everything is plain NumPy and works on a whole population of organizations at once.
"""

import numpy as np


def generate_contribution_table(N, K):
    """Random fitness contributions: one row per attribute, one column per setting
    of the K+1 attributes that influence it. Drawn uniformly from [0, 1)."""
    return np.random.rand(N, 2 ** (K + 1))


def performance(states, table, N, K):
    """Average fitness of each organization in a batch (shape: n_orgs x N).

    For attribute i we read attributes i, i+1, ... i+K (wrapping), turn those K+1
    bits into a column index, and look up the contribution.
    """
    states = np.atleast_2d(states)
    powers = 2 ** np.arange(K, -1, -1)            # [2**K, ..., 2**1, 2**0]
    total = np.zeros(states.shape[0])
    for i in range(N):
        cols = [(i + j) % N for j in range(K + 1)]
        total += table[i, states[:, cols] @ powers]
    return total / N


def neighbour_fitness(states, table, N, K):
    """Fitness of every one-attribute-different neighbour of each organization.
    Returns an array of shape (n_orgs, N)."""
    out = np.empty((states.shape[0], N))
    for i in range(N):
        flipped = states.copy()
        flipped[:, i] ^= 1
        out[:, i] = performance(flipped, table, N, K)
    return out


def local_search_step(states, fitness, table, N, K):
    """One period of local adaptation. Each organization moves to the FIRST
    neighbour (in attribute order) that is strictly fitter; if none is fitter it
    stays put (it has reached a local optimum). This is Levinthal's rule -- the
    first superior form discovered, not the steepest gradient."""
    nf = neighbour_fitness(states, table, N, K)
    improving = nf > fitness[:, None]
    first = np.argmax(improving, axis=1)          # index of first improving attribute
    moved = improving.any(axis=1)                 # did this org find any improvement?

    states = states.copy()
    fitness = fitness.copy()
    rows = np.where(moved)[0]
    states[rows, first[rows]] ^= 1                # flip that attribute
    fitness[rows] = nf[rows, first[rows]]
    return states, fitness


def long_jump_step(states, fitness, table, N, K):
    """One period of distant search. Each organization draws a brand-new random
    form and adopts it only if it is strictly fitter than its current form."""
    candidate = np.random.randint(2, size=states.shape)
    cand_fit = performance(candidate, table, N, K)
    better = cand_fit > fitness

    states = states.copy()
    fitness = fitness.copy()
    states[better] = candidate[better]
    fitness[better] = cand_fit[better]
    return states, fitness


def count_local_optima(table, N, K):
    """Number of local optima in a landscape: states with no strictly-fitter
    single-attribute neighbour. Evaluates all 2**N states at once and finds each
    state's neighbours by flipping one bit of its integer label."""
    labels = np.arange(2 ** N)
    bits = (labels[:, None] >> np.arange(N)) & 1
    fit = performance(bits, table, N, K)

    is_peak = np.ones(2 ** N, dtype=bool)
    for i in range(N):
        is_peak &= fit >= fit[labels ^ (1 << i)]
    return int(is_peak.sum())


def count_unique_forms(states):
    """Number of distinct organizational forms present in the population."""
    return np.unique(states, axis=0).shape[0]
