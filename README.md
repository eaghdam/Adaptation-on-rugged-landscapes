Elmira K.Aghdam
Koç University
----------------------------------------------------------------------
# Adaptation on Rugged Landscapes

A replication of Daniel Levinthal's *Adaptation on Rugged Landscapes*
(Management Science, 1997). The code reproduces the paper's simulation figures
on NK fitness landscapes, with each curve averaged over many landscapes so the
results are clean rather than noisy.

---

## The idea

Levinthal asks where the diversity of organizational forms comes from. The usual
answer is that organizations differ because their environments differ. His
alternative: even organizations in the *same* environment end up different,
because adaptation is a process of **local search on a rugged landscape**, and
where an organization lands depends on where it started. Form at founding leaves
a persistent imprint, not because organizations are inert, but because local
search on a multi-peaked landscape is path dependent.

## The model

The landscape is Kauffman's **NK model**. An organization is a string of `N`
attributes, each 0 or 1, so there are `2**N` possible forms. Fitness is the
average of `N` contributions, and the contribution of attribute `i` depends on
itself plus `K` other attributes. `K` is the degree of interaction (epistasis),
and it sets the **ruggedness** of the landscape:

- `K = 0`: every attribute contributes independently, the landscape is smooth, and
  there is a single peak.
- larger `K`: changing one attribute disturbs the contribution of `K` others, the
  landscape fractures into many local peaks.

The contribution tables are random draws, fixed once at the start; organizations
move, the landscape does not. All of this lives in `nk_model.py`.

Three kinds of change are modeled, each exactly as in the paper:

- **Local search** — examine the `N` neighbours that differ by one attribute and
  move to the first one that is strictly fitter (hill climbing). Stop at a local
  optimum.
- **Long jump** — draw a completely new random form and adopt it only if it is
  fitter (a "reorientation" / distant search).
- **Selection** — organizations do not change; lower-fitness ones are more likely
  to die and be replaced by births (random new forms or replications of fit
  survivors).

The recurring measure is the number of distinct **organizational forms** present
in a population of 100 — how much diversity survives.

## A note on averaging

A single run is noisy. Following Levinthal, every time-series figure here is the
average of **100 landscapes**, each with its own random population — which is what
turns the jagged single-run curves into smooth ones. Figure 2 is the exception:
it is a single arbitrary landscape, because its point is the shape of one
landscape's basins of attraction. Figure 8 reports the mean across 100 landscapes
with a one-standard-deviation band.

---

## Files

| File | Reproduces |
|------|------------|
| `nk_model.py` | The NK landscape and the local-search / long-jump / peak-counting machinery |
| `figure_1.py` | Figure 1 — Emergence of Order (Local Adaptation) |
| `figure_2.py` | Figure 2 — Distribution of Organizational Forms (K = 1) |
| `figure_3.py` | Figure 3 — Radiation of Forms Under Adaptation |
| `figure_4.py` | Figure 4 — Emergence of Order Under Selection |
| `figure_8.py` | Figure 8 — Variation in Landscapes (Number of Local Peaks) |
| `figures/` | The generated plots |

---

## The figures

### Figure 1 — Emergence of Order (Local Adaptation)

![Figure 1](figures/figure_1.png)

A population scattered at random over the landscape does local search only. It
begins with roughly 95 distinct forms (a random population of 100 is almost all
distinct — the paper reports 95.44, 95.57, 95.61 for the three settings) and
collapses quickly as organizations climb to local optima and stop. The asymptote
rises with `K`: on a smooth landscape (`K = 0`) everyone walks to the single peak
and diversity falls to one form; rugged landscapes have many local optima, so more
distinct forms survive. The surviving diversity is the imprint of where each
organization started.

### Figure 2 — Distribution of Organizational Forms (K = 1)

![Figure 2](figures/figure_2.png)

A single landscape, run to the point where every organization has settled on a
local optimum, then tabulated by fitness. The organizations pile up on the fitter
peaks: higher local optima have broader basins of attraction, so they capture more
of the randomly scattered starting population. Order emerges — the population
concentrates on a few forms, and a form's frequency tracks its fitness — with no
selection pressure at all.

### Figure 3 — Radiation of Forms Under Adaptation

![Figure 3](figures/figure_3.png)

The opposite starting point: every organization begins as the *same* form (zero
diversity), and both local search and long jumps are switched on. In the first few
periods about half the organizations find an attractive long jump and scatter to
distinct forms — an explosive radiation of diversity — after which local adaptation
pulls the number of forms back down toward the set of local optima. The pattern
echoes industry life cycles: early experimentation with many forms, then
convergence onto a few dominant designs. `K = 5` retains more diversity than
`K = 1`; with `K = 0`'s single peak there is nothing to sustain.

### Figure 4 — Emergence of Order Under Selection

![Figure 4](figures/figure_4.png)

Order can also emerge with no adaptation at all — purely through births and deaths.
Two things separate this from Figure 1. First, the decline is much **slower**:
selection takes the full run to do what local adaptation does in about ten periods.
Second, it is essentially **insensitive to `K`** — the three curves lie almost on
top of each other — because selection sorts on global fitness ranking, which does
not care about the local topology that makes `K` matter for search. (The faint
ordering, with higher `K` declining slightly faster, comes from the higher maximum
fitness a rugged landscape tends to produce, which sharpens selection.)

### Figure 8 — Variation in Landscapes (Number of Local Peaks)

![Figure 8](figures/figure_8.png)

For each `K`, 100 landscapes are built and their local optima counted exhaustively.
The mean climbs steeply with `K` — this is the supply of peaks that lets surviving
diversity grow with `K` in Figure 1 — and the one-standard-deviation band stays
tight, meaning any single landscape is fairly representative of its `K`. That
tightness is what justifies averaging the other figures over a sample of
landscapes. `K` runs to 8, matching the paper (which was capped there by a 1990s
memory limit).

---

## Reproducing

```bash
pip install -r requirements.txt

python figure_1.py
python figure_2.py
python figure_3.py
python figure_4.py
python figure_8.py
```

Each script writes its plot into `figures/`. Run them from the repository root so
the relative path resolves. Seeds are fixed, so the figures are reproducible.

## References

Levinthal, D. A. (1997). Adaptation on Rugged Landscapes. *Management Science*,
43(7), 934–950.

Kauffman, S. A. (1993). *The Origins of Order: Self-Organization and Selection in
Evolution*. Oxford University Press.
