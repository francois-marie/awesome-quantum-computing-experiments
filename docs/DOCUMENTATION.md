# Documentation

## Data Files

The project uses several CSV files to store experiment data.

`Year` is the year the paper first appeared on arXiv (the `YYMM` of its arXiv ID), even when
`Link` points to the journal version; a paper with no arXiv version uses the year of its
official publication. `tests/test_years.py` checks it for arXiv links.

### 1. QEC Experiments (`data/qec_exp.csv`)
- Article Title
- Link
- Year
- Platform
- Physical system: what the qubits physically are, as the paper says. Superconducting:
  Transmon, Fluxonium, Cat qubit. Atoms and ions: the element, as in `physical_qubits.csv`
  (Rubidium, Cesium, Ytterbium, Calcium). NMR: the molecule. NV: the spins used. Photons: the
  degrees of freedom. If the paper only names a commercial device, use that device's qubit type
  (IBM, Google and Zuchongzhi processors use transmons; Quantinuum H1/H2 and IonQ Forte use
  ytterbium ions).
- Device: the processor's name as the paper prints it (Sycamore, Willow, H1-1, Zuchongzhi 2.1);
  IBM backends use IBM's identifier (`ibmqx5`, `ibm_phoenix`), several devices are separated by
  `; `. A lab-built device with no name gets an empty cell and `not reported: device name` in
  Notes; an empty cell without that note means the paper has not been checked yet.
- Code Parameters
- Code Name
- Notes

### 2. Magic State Distillation (`data/msd_exp.csv`)
- Article Title
- Link
- Year
- Platform
- Notes

### 3. Entangled State Error (`data/entangled_state_error_exp.csv`)
- Article Title
- Link
- Year
- Platform
- Entangled State Error
- Notes

### 4. Qubit Count (`data/qubit_count.csv`)
- Article Title
- Link
- Year
- Platform
- Number of qubits
- Notes

### 5. Coherence Times (`data/physical_qubits.csv`)
- Article Title
- Link
- Year
- Platform
- Code Name (qubit type, e.g. Transmon, Fluxonium)
- Physical system
- T1, T2 (seconds)
- Notes

### 6. Research Groups (`data/research_groups.csv`, generated)
One row per unique paper link, produced by `make groups` (`scripts/fetch_research_groups.py`)
from OpenAlex: `Research Group`, `Institutions`, `Org Type` (industry / academic / mixed),
`Country`, `Source`. Rows with `Source = manual` are never overwritten, so fix a wrong
affiliation by editing the row and setting `Source` to `manual`.

Fill or check a row from the affiliations printed on the linked version of the paper:

- `Research Group`: the first institution of the first author, in its short form (Delft,
  Innsbruck, IBM Research, Institut d'Optique, ...): one per paper, no PI or partner suffix.
  "Present address" lines don't count; a paper signed "X and Collaborators" counts as X.
- `Institutions`: every institution on the paper, `; ` separated, starting with the
  `Research Group`. Both use the same short names: `ALIASES` in
  `scripts/fetch_research_groups.py` maps name variants and sub-units to one name
  (QuTech → Delft, Joint Quantum Institute → Maryland, ...); add a variant there, not a
  new spelling in the CSV.
- `Org Type`: `industry` if the first author has a company affiliation, `mixed` if any
  author does, `academic` otherwise (national labs count as academic). Companies are
  listed under `companies` in `config.yaml`: add a new one there, or the paper fails
  the tests and the institutions chart shows it as academic.
- `Country`: the most frequent country among the authors' affiliations.
- `qec_exp.csv`'s `Research Group` column must equal this file's label for the same link,
  and each paper has a single link across all CSVs (`tests/test_research_groups.py`).

## Website

The site in `site/` is an [Astro](https://astro.build) app (React islands, Tailwind, shadcn/ui,
Apache ECharts). It reads the CSV files and the figure JSON in `out/figures/` at build time:

```bash
make plots        # writes out/figures/*.json (plus PNG and PDF)
cd site && npm install && npm run dev
```

Plot *content* (traces, fits, legend groups, hover text) is defined once in `src/plotting`
and exported by `BasePlot.export_to_figure_json`; the site only restyles it
(`site/src/lib/figure.ts`). Rankings, records and milestone estimates are computed in
`site/src/lib/metrics.ts` from the CSVs.

## Generating Plots

### Individual Plots

Each plot can be generated separately:

```bash
# Generate qubit count evolution plot
python -m src.plotting.qubit_count_plot

# Generate entangled error plot
python -m src.plotting.entangled_error_plot

# Generate QEC time evolution plot
python -m src.plotting.qec_time_plot

# Generate NKD plot
python -m src.plotting.nkd_plot
```

### All Plots

Use the Makefile to generate all plots:

```bash
make plots
```

## Generating README

The README.md file is automatically generated from the data:

```bash
make readme
```

## Configuration

The `config.yaml` file contains all configuration settings:

- File paths
- Plot settings
- Visual style parameters

## Development

### Running Tests

```bash
# Run all tests
make test

# Run specific test file
pytest tests/test_plotting.py

# Run with coverage
pytest --cov=src tests/
```

### Code Structure

#### Plotting Classes
- `BasePlot`: Abstract base class for all plots
- `QubitCountPlot`: Qubit count evolution plot
- `EntangledErrorPlot`: Entangled state error plot
- `QECTimePlot`: QEC implementation timeline
- `NKDPlot`: [n,k,d] parameter space plot

#### Markdown Generation
- `BaseSection`: Base class for markdown sections
- `ExperimentSection`: Base class for experiment sections
- `MarkdownGenerator`: Main class for README generation 