# Awesome Quantum Computing Experiments

> A curated, machine-readable database of quantum computing experiments, with an emphasis on quantum error correction. 247 entries from 206 papers, every one of them a row in a CSV file.

[![CI](https://github.com/francois-marie/awesome-quantum-computing-experiments/actions/workflows/ci.yml/badge.svg)](https://github.com/francois-marie/awesome-quantum-computing-experiments/actions/workflows/ci.yml)
[![arXiv](https://img.shields.io/badge/arXiv-2507.03678-b31b1b.svg)](https://arxiv.org/abs/2507.03678)
[![Entries](https://img.shields.io/badge/entries-247-blue.svg)](#the-data)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

Interactive plots, filterable tables, [platform rankings](https://francoismarieleregent.xyz/awesome-quantum-computing-experiments/rankings) (spider charts, replayable by year) and [research groups](https://francoismarieleregent.xyz/awesome-quantum-computing-experiments/groups) live on the **[website](https://francoismarieleregent.xyz/awesome-quantum-computing-experiments)**. This README is generated from the same data by `make readme`.

## The data

**Everything in this repository comes from five CSV files in [`data/`](data/).** The plots below, the interactive website, and the paper lists further down are all generated from them. To add or fix an experiment, edit a CSV row and open a pull request; CI regenerates the README and the plots.

| File | What it tracks | Entries | Key columns |
|---|---|---:|---|
| [`qec_exp.csv`](data/qec_exp.csv) | Quantum error correction experiments | 111 | Code Name, Code Parameters [[n,k,d]], Platform, Physical system, Device, Year, Research Group |
| [`msd_exp.csv`](data/msd_exp.csv) | Magic state preparation, distillation and code switching | 16 | Magic State, Fidelity, Acceptance Rate, QEC Code, Experiment Type |
| [`entangled_state_error_exp.csv`](data/entangled_state_error_exp.csv) | Entangled state and two-qubit gate errors | 43 | Entangled State Error, Platform, Year |
| [`qubit_count.csv`](data/qubit_count.csv) | Physical qubit count records | 28 | Number of qubits, Platform, Year |
| [`physical_qubits.csv`](data/physical_qubits.csv) | Coherence times of physical qubits | 49 | Physical system, T1, T2, Platform, Year |

Every file also carries `Article Title`, `First Author`, `Link`, `Year`, `Platform` and free-text `Notes`. A sixth file, [`research_groups.csv`](data/research_groups.csv), maps each paper to its research group and organisation type (industry / academic / mixed); it is generated from [OpenAlex](https://openalex.org) by `make groups` and hand-corrected rows are kept. The full column reference is in [docs/DOCUMENTATION.md](docs/DOCUMENTATION.md) and the submission rules in [docs/CONTRIBUTING.md](docs/CONTRIBUTING.md).

## Plots

Static exports of the interactive website plots. Regenerate them with `make plots` (PNG in `out/png`, PDF in `out/pdf`, figure JSON for the website in `out/figures`).

| | |
|---|---|
| [![Entangled state error](out/png/entangled_error_plot.png)](https://francoismarieleregent.xyz/awesome-quantum-computing-experiments/#entangled-state-error)<br>**Entangled state error** ([interactive](https://francoismarieleregent.xyz/awesome-quantum-computing-experiments/#entangled-state-error)) | [![Qubit count](out/png/qubit_count_plot.png)](https://francoismarieleregent.xyz/awesome-quantum-computing-experiments/#qubit-count)<br>**Qubit count** ([interactive](https://francoismarieleregent.xyz/awesome-quantum-computing-experiments/#qubit-count)) |
| [![Coherence times (T1, T2)](out/png/coherence_times_plot.png)](https://francoismarieleregent.xyz/awesome-quantum-computing-experiments/#coherence-times)<br>**Coherence times (T1, T2)** ([interactive](https://francoismarieleregent.xyz/awesome-quantum-computing-experiments/#coherence-times)) | [![Magic state error vs acceptance rate](out/png/msd_plot.png)](https://francoismarieleregent.xyz/awesome-quantum-computing-experiments/#magic-state)<br>**Magic state error vs acceptance rate** ([interactive](https://francoismarieleregent.xyz/awesome-quantum-computing-experiments/#magic-state)) |
| [![Magic state error over time](out/png/msd_error_evolution_plot.png)](https://francoismarieleregent.xyz/awesome-quantum-computing-experiments/#magic-state-evolution)<br>**Magic state error over time** ([interactive](https://francoismarieleregent.xyz/awesome-quantum-computing-experiments/#magic-state-evolution)) | [![QEC timeline](out/png/qec_timeline_aggregated.png)](https://francoismarieleregent.xyz/awesome-quantum-computing-experiments/#qec-timeline)<br>**QEC timeline** ([interactive](https://francoismarieleregent.xyz/awesome-quantum-computing-experiments/#qec-timeline)) |
| [![[[n, k, d]] code parameters](out/png/nkd_plot_aggregated.png)](https://francoismarieleregent.xyz/awesome-quantum-computing-experiments/#nkd)<br>**[[n, k, d]] code parameters** ([interactive](https://francoismarieleregent.xyz/awesome-quantum-computing-experiments/#nkd)) | [![QEC experiments per platform (cumulative)](out/png/experiment_counts.png)](https://francoismarieleregent.xyz/awesome-quantum-computing-experiments/#experiment-counts)<br>**QEC experiments per platform (cumulative)** ([interactive](https://francoismarieleregent.xyz/awesome-quantum-computing-experiments/#experiment-counts)) |
| [![QEC experiments per platform (yearly)](out/png/experiment_counts_yearly.png)](https://francoismarieleregent.xyz/awesome-quantum-computing-experiments/#experiment-counts-yearly)<br>**QEC experiments per platform (yearly)** ([interactive](https://francoismarieleregent.xyz/awesome-quantum-computing-experiments/#experiment-counts-yearly)) | [![QEC experiments per code (cumulative)](out/png/qec_cumulative_growth.png)](https://francoismarieleregent.xyz/awesome-quantum-computing-experiments/#qec-cumulative)<br>**QEC experiments per code (cumulative)** ([interactive](https://francoismarieleregent.xyz/awesome-quantum-computing-experiments/#qec-cumulative)) |
| [![QEC codes by platform](out/png/qec_platform_sunburst.png)](https://francoismarieleregent.xyz/awesome-quantum-computing-experiments/#qec-sunburst)<br>**QEC codes by platform** ([interactive](https://francoismarieleregent.xyz/awesome-quantum-computing-experiments/#qec-sunburst)) | [![Papers per year, industry vs academia](out/png/papers_by_org_type.png)](https://francoismarieleregent.xyz/awesome-quantum-computing-experiments/#papers-by-org-type)<br>**Papers per year, industry vs academia** ([interactive](https://francoismarieleregent.xyz/awesome-quantum-computing-experiments/#papers-by-org-type)) |
| [![Top research groups](out/png/top_research_groups.png)](https://francoismarieleregent.xyz/awesome-quantum-computing-experiments/#top-research-groups)<br>**Top research groups** ([interactive](https://francoismarieleregent.xyz/awesome-quantum-computing-experiments/#top-research-groups)) | [![Top institutions, any author](out/png/top_institutions.png)](https://francoismarieleregent.xyz/awesome-quantum-computing-experiments/#top-institutions)<br>**Top institutions, any author** ([interactive](https://francoismarieleregent.xyz/awesome-quantum-computing-experiments/#top-institutions)) |
| [![Platform rankings per metric (spider charts)](out/png/rankings_radar.png)](https://francoismarieleregent.xyz/awesome-quantum-computing-experiments/rankings)<br>**Platform rankings per metric (spider charts)** ([interactive](https://francoismarieleregent.xyz/awesome-quantum-computing-experiments/rankings)) |  |

## Contents

- [Quantum Error Correction](#quantum-error-correction)
	- [Repetition Code](#repetition-code)
	- [[[5,1,3]] Perfect Code](#513-perfect-code)
	- [Bell State](#bell-state)
	- [Color Code](#color-code)
	- [Surface Code](#surface-code)
	- [Four-qubit Code](#four-qubit-code)
	- [Bacon-Shor Code](#bacon-shor-code)
	- [Cluster State](#cluster-state)
	- [Heavy-hexagon Code](#heavy-hexagon-code)
	- [Post-selected PI Code](#post-selected-pi-code)
	- [Bivariate Bicycle Code](#bivariate-bicycle-code)
	- [Carbon Code](#carbon-code)
	- [GSE Code](#gse-code)
- [Magic State](#magic-state)
	- [Preparation](#preparation)
		- [|CZ>](#magic-state-cz)
		- [|H>](#magic-state-h)
		- [|M>](#magic-state-m)
		- [|T>](#magic-state-t)
	- [Distillation](#distillation)
		- [4 to 2](#protocol-4-to-2)
		- [5 to 1](#protocol-5-to-1)
	- [Code Switching](#code-switching)
- [Entangled State Error](#entangled-state-error)
	- [Ion traps](#ion-traps)
	- [Superconducting circuits](#superconducting-circuits)
	- [Neutral atoms](#neutral-atoms)
	- [Semiconductor spins](#semiconductor-spins)
	- [Photons](#photons)
- [Qubit Count](#qubit-count)
	- [Ion traps](#ion-traps-1)
	- [Superconducting circuit](#superconducting-circuit)
	- [Neutral atoms](#neutral-atoms-1)
	- [Semiconductor spins](#semiconductor-spins-1)
	- [NV centers](#nv-centers)
- [Physical Qubits](#physical-qubits)
	- [Superconducting circuit](#superconducting-circuit-1)
	- [Neutral atoms](#neutral-atoms-2)
	- [Ion traps](#ion-traps-2)
	- [Semiconductor](#semiconductor)
	- [NV centers](#nv-centers-1)
	- [Graphene](#graphene)
	- [Semiconductor spins](#semiconductor-spins-2)

## Quantum Error Correction

### Repetition Code

[Error Correction Zoo entry](https://errorcorrectionzoo.org/c/quantum_repetition)

- [Experimental Quantum Error Correction](https://arxiv.org/abs/quant-ph/9802018) (1998) - [3,1,3], d=1 on NMR, not reported: device name
- [Realization of quantum error correction](https://doi.org/10.1038/nature03074) (2004) - [3,1,3], d=1 on Ion traps
- [Demonstration of Sufficient Control for Two Rounds of Quantum Error Correction in a Solid-State Ensemble Quantum Information Processor](https://arxiv.org/abs/1108.4842) (2011) - [3,1,3], d=1 on NMR, not reported: device name
- [Experimental Repetitive Quantum Error Correction](https://doi.org/10.1126/science.1203329) (2011) - [3,1,3], d=1 on Ion traps
- [Experimental quantum error correction with high fidelity](https://arxiv.org/abs/1109.4821) (2011) - [3,1,3], d=1 on NMR, not reported: device name
- [Realization of Three-Qubit Quantum Error Correction with Superconducting Circuits](https://arxiv.org/abs/1109.4948) (2011) - [3,1,3], d=1 on Superconducting circuit, not reported: device name
- [Quantum error correction in a solid-state hybrid spin register](https://arxiv.org/abs/1309.6424) (2013) - [[3,1,3]] on NV centers, not reported: device name
- [Detecting bit-flip errors in a logical qubit using stabilizer measurements](https://arxiv.org/abs/1411.5542) (2014) - [3,1,3], d=1 on Superconducting circuit, not reported: device name
- [State preservation by repetitive error detection in a superconducting quantum circuit](https://arxiv.org/abs/1411.7403) (2014) - [3,1,3]-[5,1,5], d=1 on Superconducting circuit, not reported: device name
- [Repeated quantum error correction on a continuously encoded qubit by real-time feedback](https://arxiv.org/abs/1508.01388) (2015) - [3,1,3], d=1 on NV centers, not reported: device name
- [A repetition code of 15 qubits](https://arxiv.org/abs/1709.00990) (2017) - [3,1,3]-[8,1,8], d=1 on Superconducting circuit (ibmqx3)
- [Benchmarking near-term devices with quantum error correction](https://arxiv.org/abs/2004.11037) (2020) - [3,1,3]-[22,1,22], d=1 on Superconducting circuit (ibmq_rochester)
- [Exponential suppression of bit or phase flip errors with repetitive error correction](https://arxiv.org/abs/2102.06132) (2021) - [3,1,3]-[11,1,11], d=1 on Superconducting circuit (Sycamore)
- [Suppressing quantum errors by scaling a surface code logical qubit](https://arxiv.org/abs/2207.06431) (2022) - [3,1,3]-[25,1,25], d=1 on Superconducting circuit (Sycamore), Repetition codes below threshold
- [Effectiveness of the syndrome extraction circuit with flag qubits on IBM quantum hardware](https://arxiv.org/abs/2403.10217) (2024) - [3,1,3]-[9,1,9], d=1 on Superconducting circuit (ibm_kyoto), ibm_kyoto (127 qubits); repetition code with 0, 1 or 2 flag qubits between each data and syndrome qubit (d - 1 syndrome qubits, up to 4(d - 1) flags), bit-flip and phase-flip runs done separately; 10 syndrome-extraction cycles; Lambda 3.49 (no flags), 2.62 (one flag), 2.14 (two flags) with a calibration-weighted MWPM (PyMatching) decoder; median ECR error 9.2e-3 over the 127 qubits (IBM calibration); no postselection described; not reported: postselection rate, half life, circuit runtime, total physical gates, total two-qubit gates
- [Hardware-efficient quantum error correction using concatenated bosonic qubits](https://arxiv.org/abs/2409.13025) (2024) - [[3,1,3]], [[5,1,5]] on Superconducting circuit, Repetition cat codes below threshold; not reported: device name
- [Quantum error correction below the surface code threshold](https://arxiv.org/abs/2408.13687) (2024) - [3,1,3]-[29,1,29], d=1 on Superconducting circuit (Willow), Repetition codes below threshold; device named Willow in Lacroix 2024, arXiv:2412.14256
- [Soft information decoding with superconducting qubits](https://arxiv.org/abs/2411.16228) (2024) - [3,1,3]-[51,1,51], d=1 on Superconducting circuit (ibm_sherbrooke), IBM Sherbrooke (127-qubit Eagle); distances below 51 subsampled from the d = 51 chain (2d - 1 = 101 qubits); up to 100 rounds (main data T = 50); ancillas not reset; soft-information MWPM from analog readout vs hard MWPM: Lambda 1.31-1.36 hard, 1.53-1.83 soft at T = 50 (Table I), threshold 24.4% higher, up to 30x lower logical error; leaked shots kept, no post-selection; not reported: half life, circuit runtime, total physical gates, total two-qubit gates, two-qubit gate error
- [Transversal CNOT gate with multi-cycle error correction](https://arxiv.org/abs/2406.12267) (2024) - 2 x [3,1,3]-[7,1,7] on Superconducting circuit (ibm_sherbrooke; ibm_torino), ibm_sherbrooke (d = 3, 5), ibm_torino (d = 3, 5, 7), ibm_brisbane (extra runs in Appendix E, Fig. 20: logical error falls with code size for bit flips but not for phase flips); two flagged repetition-code logical qubits (d - 1 syndrome and 2(d - 1) flag qubits each) joined by a transversal CNOT through d mediating qubits on heavy-hex, 3d + 6(d - 1) qubits in total; up to 5 syndrome-extraction rounds before and 5 after the gate; bit-flip and phase-flip runs done separately; abstract: errors suppressed with code size up to 57 qubits over 10 rounds; MWPM (PyMatching) decoder; no post-selection; one round ~1.9 us (ibm_torino), ~4.1 us (ibm_sherbrooke); median two-qubit error from IBM calibration: CZ 4.78e-3 (ibm_torino), ECR 7.72e-3 (ibm_sherbrooke), ECR 8.02e-3 (ibm_brisbane); not reported: half life, circuit runtime, total physical gates, total two-qubit gates
- [Realizing Lattice Surgery on Two Distance-Three Repetition Codes with Superconducting Qubits](https://arxiv.org/abs/2501.04612) (2025) - 2 x [3,1,3] on Superconducting circuit, The two d = 3 bit-flip repetition codes produced by splitting the surface code (see the Surface Code row); decoded ZL1 ZL2 expectation value 0.730(3) after lattice surgery (raw 0.189(5)); repetition-code memory run for 20 syndrome-extraction cycles; not reported: device name, postselection rate, number of ancillae, total number of qubits, half life, circuit runtime, total physical gates, total two-qubit gates
- [Repeated ancilla reuse for logical computation on a neutral atom quantum computer](https://arxiv.org/abs/2506.09936) (2025) - [3,1,3]-[9,1,9], d=1 on Neutral atoms, Ring repetition code; lost atoms replaced and reservoir reloaded mid-circuit; not reported: device name
- [A digitally controlled silicon quantum processing unit](https://arxiv.org/abs/2604.16216) (2026) - [5,1,5], d=1 on Semiconductor spins, Silicon exchange-only qubits; 5 data + 2 reused ancillas; not reported: device name
- [Flexible quantum error correction in silicon](https://arxiv.org/abs/2612.31343) (2026) - [3,1,3]-[9,1,9], d=1 on Semiconductor spins, Exchange-only silicon processor, 54 quantum dots forming up to 18 triple-dot qubits; with leakage heralds, Lambda = 11.95(11) and logical error per round 8.7(1.3)e-7 at d = 9 (Tesseract); lower distances are subsets of the d = 9 data; three mobile ancillae work in parallel; a separate 9-data-qubit stability experiment shows rare time-correlated errors, about one event per 150,000 rounds; one round takes 94.525 us; not reported: device name, round count, postselection rate, number of ancillae, half life, circuit runtime, total physical gates, total two-qubit gates
- [Opportunities and challenges in scaling quantum error detection on hardware](https://arxiv.org/abs/2605.02861) (2026) - [3,1,3]-[15,1,15], d=1 on Superconducting circuit (ibm_kyiv; ibm_fez), IBM Kyiv (memory, n = 3-15: the Fig. 2 caption lists 3-9, Fig. 2b plots up to 15) and IBM Fez (logical Bell state, n = 3, 5, 7 per block); error detection only: unitary encoding, up to D = 100 logical X gates, final measurement keeping codewords; encoded <Z> better than physical on average and converging exponentially in n; not reported: postselection rate, half life, circuit runtime, total physical gates, total two-qubit gates
- [Quantum error correction with the toric code](https://arxiv.org/abs/2606.04079) (2026) - [3,1,3], [7,1,7], d=1 on Neutral atoms, Phase-sensitive repetition-code memory (d = 3, 7) keeping logical information beyond the physical atom lifetime; mid-circuit measurement and atom replacement every cycle, reservoir reloading every 20 cycles, 0.5 s idle per cycle; Half life column holds the logical 1/e lifetimes, 44(1) s (d = 3) and 225(33) s (d = 7); not reported: device name

### [[5,1,3]] Perfect Code

[Error Correction Zoo entry](https://errorcorrectionzoo.org/c/stab_5_1_3)

- [Benchmarking Quantum Computers: The Five-Qubit Error Correcting Code](https://arxiv.org/abs/quant-ph/0101034) (2001) - [[5,1,3]] on NMR, not reported: device name
- [Experimental implementation of encoded logical qubit operations in a perfect quantum error correcting code](https://arxiv.org/abs/1208.4797) (2012) - [[5,1,3]] on NMR, not reported: device name
- [Experimental exploration of five-qubit quantum error correcting code with superconducting qubits](https://arxiv.org/abs/1907.04507) (2019) - [[5,1,3]] on Superconducting circuit, not reported: device name

### Bell State

- [Demonstration of a quantum error detection code using a square lattice of four superconducting qubits](https://www.nature.com/articles/ncomms7979) (2014) - [[2,0,2]] on Superconducting circuit, not reported: device name
- [Entanglement stabilization using ancilla-based parity detection and real-time feedback in superconducting circuits](https://www.nature.com/articles/s41534-019-0185-4) (2019) - [[2,0,2]] on Superconducting circuit, not reported: device name
- [Protecting quantum entanglement from leakage and qubit errors via repetitive parity measurements](https://arxiv.org/abs/1905.12731) (2019) - [[2,0,2]] on Superconducting circuit, not reported: device name
- [Demonstration of quantum error detection in a silicon quantum processor](https://arxiv.org/abs/2509.24766) (2025) - [[2,0,2]] on Semiconductor spins, Donor-based silicon processor: four 31P nuclear-spin qubits and one electron spin as auxiliary; [[2,0,2]] error detection on an encoded Bell state, SX and SZ measured once at the end through two nuclear syndrome qubits (N1, N4); errors corrected by Pauli-frame update in post-processing, no postselection; Bell state recovered with 79.0(1.4)% fidelity; stabilizer success probabilities 90.6(1.5)% (SZ) and 94.03(1.0)% (SX); 4-qubit GHZ fidelity 88.5(2.3)%; not reported: device name, half life, circuit runtime, total physical gates, total two-qubit gates

### Color Code

[Error Correction Zoo entry](https://errorcorrectionzoo.org/c/color)

- [Experimental Quantum Computations on a Topologically Encoded Qubit](https://arxiv.org/abs/1403.5426) (2014) - [[7,1,3]] on Ion traps, not reported: device name
- [Fault-tolerant quantum error detection](https://arxiv.org/abs/1611.06946) (2016) - [[4,2,2]] on Ion traps, not reported: device name
- [Experimental demonstration of fault-tolerant state preparation with superconducting qubits](https://arxiv.org/abs/1705.09259) (2017) - [[4,2,2]] on Superconducting circuit, not reported: device name
- [A quantum processor based on coherent transport of entangled atom arrays](https://arxiv.org/abs/2112.03923) (2021) - [[7,1,3]] on Neutral atoms, not reported: device name
- [Logical quantum processor based on reconfigurable atom arrays](https://arxiv.org/abs/2312.03982) (2023) - [[7,1,3]], [[8,3,2]] on Neutral atoms, not reported: device name
- [Benchmarking logical three-qubit quantum Fourier transform encoded in the Steane code on a trapped-ion quantum computer](https://arxiv.org/abs/2404.08616) (2024) - [[7,1,3]] on Ion traps (H2-1), Quantinuum H2-1 (32 qubits); logical 3-qubit QFT with transversal logical CNOTs and non-fault-tolerant |pi/8> injection + teleportation (recursive-teleportation and ancilla-assisted methods); no syndrome-extraction rounds, real-time correction from destructive measurements; logical CNOT RB fidelity 0.9980(8), logical T 0.990(1); ancilla-assisted QFT process-fidelity lower bound 0.50(1) raw, 0.69(2) post-selected; post-selection keeps 35% (recursive) and 31% (ancilla-assisted) of shots; two-qubit gate counts from Table II; not reported: number of ancillae, half life, circuit runtime, total physical gates
- [Experimental Demonstration of Logical Magic State Distillation](https://arxiv.org/abs/2412.15165) (2024) - [[7, 1, 3]], [[17,1,5]] on Neutral atoms (Gemini-class)
- [Scaling and logic in the color code on a superconducting quantum processor](https://arxiv.org/abs/2412.14256) (2024) - [[7, 1, 3]], [[19,1,5]] on Superconducting circuit (Willow)
- [Demonstration of measurement-free universal fault-tolerant quantum computation](https://arxiv.org/abs/2506.22600) (2025) - [[8,3,2]] on Ion traps, 16-qubit 40Ca+ trapped-ion device; measurement-free fault-tolerant universal gate set on the [[8,3,2]] code: transversal CCZ and logical H by injection (4 auxiliary qubits, 26 two-qubit gates); Grover search on 3 logical qubits with success probability 0.40(4); H on logical qubit 0 up to 81(3)% fidelity keeping 10% of runs, state initialization keeps 30-60% depending on basis (App. G); not reported: device name, half life, circuit runtime, total physical gates, total two-qubit gates
- [Magic state cultivation on a superconducting quantum processor](https://doi.org/10.48550/arXiv.2512.13908) (2025) - [[7,1,3]] on Superconducting circuit (Willow), Willow processor. Magic state cultivation via fault-tolerant logical H_L measurement + postselection, kickback tomography (KT) characterization, |T> fidelity 0.9999(1); 40x improvement over injection; fault distance 3; error scales as p^3, RL-calibrated control, each QEC cycle = 30 two-qubit gates + 6 measurements
- [Continuous-angle logical rotations in the Steane code](https://arxiv.org/abs/2608.20676) (2026) - [[7,1,3]] on Ion traps (Forte), IonQ Forte (36-qubit register); transversal physical Z(theta) rotation followed by Steane syndrome extraction and decoding gives a syndrome-dependent logical Z rotation; a full round uses 16 fresh ancillas, the two-round protocol (+theta, -theta) measures X-type syndromes only with 8 ancillas per round; corrections in post-processing (no mid-circuit measurement on Forte); postselected on untriggered state-preparation flags; not reported: postselection rate, total number of qubits, half life, circuit runtime, total physical gates, total two-qubit gates
- [Error Detection versus Zero-Noise Extrapolation for Logical CCZ Magic in the [[8,3,2]] Code on Heavy-Hex and Trapped-Ion Processors](https://arxiv.org/abs/2612.04259) (2026) - [[8,3,2]] on Superconducting circuit (ibm_fez; ibm_kingston), ibm_fez and ibm_kingston (IBM Heron r2); [[8,3,2]] code with transversal CCZ, two-copy Bell sampling of CCZ magic on 16 qubits (two blocks), static preparation and destructive readout; postselected W2 = 1.534 +- 0.056 bits (ibm_fez) and 1.474 +- 0.057 (ibm_kingston) vs ideal 1.5406, 1.331 and 1.360 unencoded, 1.419 and 1.457 with ZNE at lambda = 3; acceptance 41.2% / 41.5% for the 16-qubit circuit (125 / 136 CZ), 89.1-89.7% for the 9-qubit block with one flag ancilla; median CZ error 0.0024 (ibm_fez), 0.0016 (ibm_kingston) from IBM calibration; not reported: half life, circuit runtime, total physical gates
- [Error Detection versus Zero-Noise Extrapolation for Logical CCZ Magic in the [[8,3,2]] Code on Heavy-Hex and Trapped-Ion Processors](https://arxiv.org/abs/2612.04259) (2026) - [[8,3,2]] on Ion traps (Forte Enterprise), IonQ Forte Enterprise (36 qubits, via Open Quantum); 16-qubit two-copy Bell sampling of CCZ magic in two [[8,3,2]] blocks (32 CNOT), 300 shots; postselected W2 = 1.678 +- 0.291 bits (ideal 1.5406), acceptance 63.3%; 2Q fidelity 98.63% (IonQ calibration, statistic not stated); not reported: half life, circuit runtime, total physical gates
- [Error-corrected phase estimation averaged over variable grids on a trapped-ion quantum computer: hyperacuity spectra of a CO molecule adsorbed onto χ-Fe5C2](https://arxiv.org/abs/2605.29674) (2026) - [[7,1,3]] on Ion traps (H2-2), Quantinuum H2-2; logical QPE circuits in the Steane code with flag-based fault-tolerant encoding (11 physical CNOTs) and offline bit-flip correction, no online error correction, non-fault-tolerant logical rotations; 233 of 8000 shots discarded by the flags (discard ratio 0.029); not reported: number of ancillae, total number of qubits, half life, circuit runtime, total physical gates, total two-qubit gates
- [Flexible quantum error correction in silicon](https://arxiv.org/abs/2612.31343) (2026) - [[7,1,3]] on Semiconductor spins, Exchange-only silicon processor, 54 quantum dots forming up to 18 triple-dot qubits; Steane code with flagged stabilizers; logical error per round 0.0908(9) (correlated matching, average of both bases); round count read from the axis of Fig. 2b; one round takes 136.325 us; not reported: device name, postselection rate, number of ancillae, half life, circuit runtime, total number of qubits, total physical gates, total two-qubit gates
- [Improved quantum processor logical error rates via correction and detection](https://www.nature.com/articles/s41586-026-10628-y) (2026) - [[16,4,4]] on Ion traps, Tesseract subsystem colour code from self-dual [[16,6,4]] tesseract code (2 encoded qubits sacrificed as gauge qubits), distance 4, 4 logical qubits; one code block = 18 physical qubits (16 data + 2 reused ancillae); X and Z stabilisers measured in parallel, 8 CNOTs per weight-4 measurement pair = 64 CNOTs/round; Quantinuum H2; up to 5 rounds of post-selected fault-tolerant EC; graph states up to 12 logical qubits (cube graph = 12 logical CNOTs, 12-qubit cat = 11 logical CNOTs); acceptance >=50% (50-90%); logical error ~0.02% per round (2.1e-4/round fit); two-qubit gate count reported only per round (64 CNOTs/round), no per-experiment total tabulated; tesseract experiments from arXiv:2409.04628
- [Logical IQP circuits with in-place entangling gates on a neutral atom quantum processor](https://arxiv.org/abs/2612.14493) (2026) - [[8,3,2]] on Neutral atoms (Sqale), Infleqtion Sqale, 133Cs hyperfine qubits; 30 logical qubits in ten [[8,3,2]] blocks; hypergraph-state sampling circuit with 4 logical CCZ gates; error detection at the final readout only (parity checks and atom loss), state preparation not fault tolerant; normalized linear XEB fidelity 20.5% (95% interval 5.79-44.19%) with strict postselection, 39 of 88,218 shots kept; 6.8% with single-erasure recovery, 1,408 shots kept; 100 CZ gates for state preparation plus 36 between blocks; a second experiment samples a mortgage-pooling optimization circuit; typical CZ fidelity 98.8% conditioned on atom retention; not reported: half life, circuit runtime, total physical gates
- [Magic gates below the color code threshold](https://arxiv.org/abs/2612.27134) (2026) - [[7,1,3]], [[17,1,5]], [[19,1,5]] on Ion traps (Helios), Quantinuum Helios (98 qubits); color codes at d = 3 and, at d = 5, on the 4.8.8 ([[17,1,5]]) and 6.6.6 ([[19,1,5]]) lattices; Steane-style memory: infidelity per teleportation 1.7e-4 (d = 3), 7.4e-5 (4.8.8) and 8.4e-5 (6.6.6), Lambda = 2.32 (+0.63/-0.50) and 2.03 (+0.55/-0.43), two teleportations per error-correction cycle; teleported logical T gates with real-time decoding: entanglement infidelity 3.5(5)e-4 (4.8.8) and 4.1 (+0.6/-0.5)e-4 (6.6.6), Lambda = 1.8 (+0.4/-0.3) and 1.6 (+0.3/-0.2), sequences of up to 1000 T gates (6.6.6); round count = 80 teleportations of the longest memory, i.e. 40 full cycles; postselection rate = memory shots completed within three state-preparation attempts (d = 3, 4.8.8, 6.6.6); ancillae and qubits = peak in use in the T-gate experiment (d = 3, 4.8.8, 6.6.6); runtime (median) and two-qubit gates (mean) for one 1000-T-gate shot (Table S11); not reported: half life, total physical gates
- [Opportunities and challenges in scaling quantum error detection on hardware](https://arxiv.org/abs/2605.02861) (2026) - [[7,1,3]], [[19,1,5]], [[37,1,7]] on Superconducting circuit (ibm_boston), IBM Boston; logical Bell states of two triangular color-code blocks (family [[(3d^2+1)/4,1,d]]), d = 3, 5, 7; error detection only (unitary encoding, final measurement keeping codewords); d = 3 better than physical at all depths, d = 5 better up to D = 20, d = 7 gave no codewords in 10^6 shots; 'up to 74 physical qubits and 3146 physical two-qubit gates'; kept fraction only plotted (Fig. 4); not reported: postselection rate as a number, half life, circuit runtime, total physical gates
- [Quantum error correction well below the color code threshold](https://arxiv.org/abs/2610.24077) (2026) - [[7,1,3]], [[19,1,5]], [[37,1,7]] on Ion traps (Helios-1), Quantinuum Helios; triangular color codes d = 3, 5, 7 (family [[(3d^2+1)/4,1,d]]); memory with r = 20 cycles, 6, 2 and 1 experiments in parallel per shot; logical error per cycle 5.5(4)e-4, 3.8(+1/-0.8)e-5 and 5(+4/-2)e-6 for d = 3, 5, 7 (Tesseract decoder), Lambda = 12(+3/-2); encoded two-qubit Clifford RB at d = 3, 5 with up to 29 syndrome-extraction rounds: 7(+3/-3)e-5 per logical Clifford at d = 5; circuit- and hardware-level leakage reduction, offline decoding; average physical two-qubit error 8.4(2)e-4 with leakage repump; no post-selection described; not reported: postselection rate, number of ancillae, half life, circuit runtime, total physical gates, total two-qubit gates

### Surface Code

[Error Correction Zoo entry](https://errorcorrectionzoo.org/c/surface)

- [Experimental demonstration of a graph state quantum error-correction code](https://arxiv.org/abs/1404.5498) (2014) - [[4,1,2]] on Photons, not reported: device name
- [Repeated Quantum Error Detection in a Surface Code](https://arxiv.org/abs/1912.09410) (2019) - [[4,1,2]] on Superconducting circuit, not reported: device name
- [A quantum processor based on coherent transport of entangled atom arrays](https://arxiv.org/abs/2112.03923) (2021) - [[13,1,3]] surface code, [[16,2,2]] toric code on Neutral atoms, not reported: device name
- [Realization of an Error-Correcting Surface Code with Superconducting Qubits](https://arxiv.org/abs/2112.13505) (2021) - [[9,1,3]] on Superconducting circuit (Zuchongzhi 2.1), Zuchongzhi 2.1; 9 data + 8 measure qubits
- [Realizing repeated quantum error correction in a distance-three surface code](https://arxiv.org/abs/2112.03708) (2021) - [[9,1,3]] on Superconducting circuit, not reported: device name
- [Suppressing quantum errors by scaling a surface code logical qubit](https://arxiv.org/abs/2207.06431) (2022) - [[9,1,3]]-[[25,1,5]] on Superconducting circuit (Sycamore), Repetition codes below threshold
- [Logical quantum processor based on reconfigurable atom arrays](https://arxiv.org/abs/2312.03982) (2023) - [[9,1,3]], [[25,1,5]], [[49,1,7]] on Neutral atoms, not reported: device name
- [Creating entangled logical qubits in the heavy-hex lattice with topological codes](https://arxiv.org/abs/2404.15989) (2024) - [[4,1,2]], [[9,1,3]], [[16,1,4]] on Superconducting circuit (ibm_torino), ibm_torino (133 qubits); 3CX surface code on the heavy-hex vertex qubits and Bacon-Shor code on the link qubits, run together at d = 2, 3, 4 ([[n,k,d]] from the d x d grid, not printed); logical Bell state between the two codes by lattice surgery: 74.7 +- 0.5% at d = 3, T = 1 without postselection (CHSH 2.05), 93.7% at d = 2, T = 1 with postselection (CHSH 2.63); above threshold (fidelity falls with distance); MWPM decoder; postselection discards ambiguous matchings, yield only plotted (Fig. 5c); CZ error 0.54% mean, 0.38% median over the d = 4 pairs (IBM calibration, 11 Feb 2024); d = 4 Bell-pair run (Fig. 3): 32 code qubits (16 per code), 39 stabilizer ancillas (15 for 3CX = d^2 - 1, 24 Bacon-Shor gauge ancillas = 2d(d - 1)) and 7 lattice-surgery ancillas (4 for XX, 3 for ZZ; the 4th ZZ ancilla is off the device); not reported: postselection rate as a number, half life, circuit runtime, total physical gates, total two-qubit gates
- [Demonstrating a universal logical gate set in error-detecting surface codes on a superconducting quantum processor](https://arxiv.org/abs/2405.09035) (2024) - 2 x [[4,1,2]] on Superconducting circuit (Wukong), Wukong (72 transmons, 62 available), 2 x 4 region; distance-2 surface code (stabilizers XXXX, Z1Z2, Z3Z4; [[4,1,2]] not printed) without measurement qubits, errors detected by postselection on the final readout; logical CNOT fidelity 88.9(5)%, single-qubit rotations 87.4-94.4%; fault-tolerantly prepared logical states 97.7-98.0% vs 90.8-96.9% for the best physical qubits; logical Bell states 79.4-79.5% vs 74.2-74.5% physical; no break-even claimed; kept fraction only plotted (Figs. 2g, 3e, S5); average CZ XEB fidelity 97.02% on the 10 pairs used (Table S2); not reported: postselection rate as a number, half life, circuit runtime, total physical gates, total two-qubit gates
- [Demonstrating dynamic surface codes](https://arxiv.org/abs/2412.14360) (2024) - [[9,1,3]], [[25,1,5]] on Superconducting circuit (Willow)
- [Demonstrating real-time and low-latency quantum error correction with superconducting qubits](https://arxiv.org/abs/2410.05202) (2024) - 2x2 stability patch, 4 data qubits (no logical qubit) on Superconducting circuit (Ankaa-2), Rigetti Ankaa-2 (84 qubits); surface-code stability experiment (stability-8): 2x2 rotated patch, four weight-2 ZZ checks, weight-4 X check omitted, no logical qubit stored; real-time FPGA Collision Clustering decoder, mean decoding time per round 0.44-0.79 us, response time 9.6 us after 9 rounds; logical error probability per shot 28.1% at 5 rounds to 20.5% at 25 rounds (17.6% with the best offline decoder); ancillas not reset between rounds; one round ~1.7 us; median CZ interleaved-RB fidelity 97.3% on the sublattice; no postselection described; not reported: postselection rate, half life, circuit runtime, total physical gates, total two-qubit gates
- [Quantum error correction below the surface code threshold](https://arxiv.org/abs/2408.13687) (2024) - [[9,1,3]], [[25,1,5]], [[49,1,7]] on Superconducting circuit (Willow), Surface codes below threshold; device named Willow in Lacroix 2024, arXiv:2412.14256
- [Architectural mechanisms of a universal fault-tolerant quantum computer](https://arxiv.org/abs/2506.20661) (2025) - [[9,1,3]], [[25,1,5]] on Neutral atoms, 2.14x lower error per round d=3 to d=5 (four-round circuit); 0.62% per round at d=5; fresh ancilla block each round; not reported: device name
- [Experimental Quantum Error Correction below the Surface Code Threshold via All-Microwave Leakage Suppression](https://doi.org/10.1103/rqkg-dw31) (2025) - [[49,1,7]] on Superconducting circuit, Zuchongzhi 3.2; Lambda = 1.40(6); 97 of 107 qubits; memory round count not found (leakage quoted after 40 cycles)
- [Magic state cultivation on a superconducting quantum processor](https://doi.org/10.48550/arXiv.2512.13908) (2025) - [[25, 1, 5]] on Superconducting circuit (Willow), Willow processor, cultivated |T> state grafted from d=3 color code into d=5 surface-code-compatible encoding, proof-of-principle code switching, 1 extension cycle + N-1 grafted-code cycles, decoded with Tesseract (A* most-likely-error decoder), LER ~7x higher than SI1000 simulation (leakage suspected), memory experiment up to N=9 QEC cycles
- [Realizing Lattice Surgery on Two Distance-Three Repetition Codes with Superconducting Qubits](https://arxiv.org/abs/2501.04612) (2025) - [[9,1,3]] on Superconducting circuit, 17-qubit device (9 data + 8 auxiliary, no name printed); rotated d = 3 surface code split by lattice surgery into two d = 3 bit-flip repetition codes (4 X-type cycles, split, 2 Z-type cycles); logical Bell state fidelity raw 0.382(2), decoded 0.546(2), postselected 0.780(6); process fidelity raw 0.310(12), decoded 0.442(12), postselected 0.78(3); 76.8% of runs kept after leakage rejection; 20-cycle surface-code memory: error per cycle 0.078(2) (Z) and 0.111(4) (X); cycle duration 1.66 us; average two-qubit gate error (2.2 +- 1.7)%; not reported: device name, half life, circuit runtime, total physical gates, total two-qubit gates
- [Reinforcement Learning Control of Quantum Error Correction](https://arxiv.org/abs/2511.08493) (2025) - [[9,1,3]]-[[49,1,7]] on Superconducting circuit (Willow), Willow; 7.72e-4 logical error per cycle at d=7 (memory up to 150 cycles)
- [Surface code scaling on heavy-hex superconducting quantum processors](https://arxiv.org/abs/2510.18847) (2025) - [[9,1,3]], [[15,1,3]] with (dX,dZ)=(3,5),(5,3) on Superconducting circuit (ibm_aachen; ibm_marrakesh; ibm_pittsburgh), IBM Heron heavy-hex with bridge ancillas; 37 / 65 embedded qubits
- [A superconducting surface-code processor with lattice-surgery logical operations](https://arxiv.org/abs/2606.06598) (2026) - 2 x [[9,1,3]] on Superconducting circuit, 125-qubit processor; 3.65% / 2.82% error per cycle (leakage-rejected); round count >= 20; not reported: device name
- [Demonstration of Logical Error Suppression in a Surface Code Memory on a Cloud-Accessible IBM Superconducting Processor](https://arxiv.org/abs/2610.23840) (2026) - [[9,1,3]]-[[18,1,3]] rotated patches up to (dX,dZ)=(6,3)/(3,6) on Superconducting circuit (ibm_phoenix), IBM Nighthawk r2 (cloud); Lambda 1.68 (Z) / 1.85 (X); 0.22-0.24% per round at protected distance 6
- [Entangled logical qubits on a superconducting quantum processor](https://arxiv.org/abs/2610.32347) (2026) - [[9,1,3]], [[25,1,5]] on Superconducting circuit (ibm_phoenix), IBM ibm_phoenix; ~0.86% per round at d=5; lattice-surgery Bell states and teleportation
- [Error correction on an array of superconducting qubits with defective components](https://arxiv.org/abs/2607.12118) (2026) - [[9,1,3]], [[25,1,5]] on Superconducting circuit (ibm_miami), IBM ibm_miami; defect exclusion; 1.62% per round at d=5 (0.98% with leakage post-selection)
- [Flexible quantum error correction in silicon](https://arxiv.org/abs/2612.31343) (2026) - [[9,1,3]] on Semiconductor spins, Exchange-only silicon processor, 54 quantum dots forming up to 18 triple-dot qubits; rotated surface code; logical error per round 0.01670(10) (Tesseract, average of both bases), using leakage heralds as erasures; detector statistics stable over 1,000 rounds with leakage reduction, logical error fitted up to about 21 rounds (Fig. 1e); one round takes 119.735 us; not reported: device name, postselection rate, half life, circuit runtime, total physical gates, total two-qubit gates
- [Magic state cultivation with lattice-surgery escape on superconducting hardware](https://arxiv.org/abs/2611.22035) (2026) - [[25,1,5]] (after color-code cultivation) on Superconducting circuit (ibm_phoenix), IBM Nighthawk; ~0.14% error per round after escape at ~11% retainment; 10 rounds after escape
- [Quantum error correction with the toric code](https://arxiv.org/abs/2606.04079) (2026) - [[16,1,3]], [[32,1,4]] twisted toric subsystem codes, (dX,dZ)=(4,3),(6,4) on Neutral atoms, Toric code, not planar surface code; 90 cycles (det-8) / 70 (det-16) with reloading every 10 cycles; data/ancilla roles swapped each cycle; 171Yb zone-based processor, mid-circuit measurement with qubit reset and reuse; lower logical error rate for the larger code (Lambda_avg = 1.30 without reloads), which the authors call consistent with sub-threshold behaviour while cautioning against extrapolation; not reported: device name
- [Surface code logical operations on a superconducting quantum processor](https://arxiv.org/abs/2607.01473) (2026) - [[9,1,3]] on Superconducting circuit (Zuchongzhi 3.2), Zuchongzhi 3.2 (107 qubits); distance-3 rotated (XZZX) surface-code patches with merge/split, patch expansion/shrinkage, domain walls and twist defects (3x7 patch as intermediate geometry); logical CNOT average gate fidelity 0.643(2), H 0.854(1), S 0.846(1) from logical Pauli transfer matrices, no post-selection, neural-network decoding; d = 3 memory error per cycle 0.0128-0.0176 (X) and 0.0133-0.0197 (Z); round count from the 3x7 rectangular-patch memory (Fig. S4, up to 19 QEC cycles); logical gates use up to 6 cycles; 65 active qubits for the CNOT; average CZ error 5.06e-3 (parallel XEB); not reported: number of ancillae, half life, circuit runtime, total physical gates, total two-qubit gates

### Four-qubit Code

[Error Correction Zoo entry](https://errorcorrectionzoo.org/c/stab_4_2_2)

- [Fault-tolerant quantum error detection](https://arxiv.org/abs/1611.06946) (2016) - [[4,1,2]] on Ion traps, not reported: device name
- [Experimental demonstration of fault-tolerant state preparation with superconducting qubits](https://arxiv.org/abs/1705.09259) (2017) - [[4,1,2]] on Superconducting circuit, not reported: device name
- [Is error detection helpful on IBM 5Q chips ?](https://arxiv.org/abs/1705.08957) (2017) - [[4,2,2]] on Superconducting circuit (Raven)
- [Protecting quantum memories using coherent parity check codes](https://arxiv.org/abs/1709.01866) (2017) - [[4,2,2]] on Superconducting circuit (ibmqx4)
- [Fault-Tolerant Logical Gates in the IBM Quantum Experience](https://arxiv.org/abs/1806.02359) (2018) - [[4,2,2]] on Superconducting circuit (ibmqx5)
- [Testing quantum fault tolerance on small systems](https://arxiv.org/abs/1805.05227) (2018) - [[4,2,2]] on Superconducting circuit (ibmqx5)
- [Error detection on quantum computers improves accuracy of chemical calculations](https://arxiv.org/abs/1910.00129) (2019) - [[4,2,2]] on Superconducting circuit (ibmq_20_tokyo)
- [Optical demonstration of quantum fault-tolerant threshold](https://arxiv.org/abs/2012.08927) (2020) - [[4,2,2]] on Photons, not reported: device name
- [Resource Optimal Realization of Fault-Tolerant Quantum Circuit](https://ieeexplore.ieee.org/document/9171796) (2020) - [[4,2,2]] on Superconducting circuit
- [Experimental Characterization of Fault-Tolerant Circuits in Small-Scale Quantum Processors](https://arxiv.org/abs/2112.04076) (2021) - [[4,2,2]] on Superconducting circuit (ibmq_santiago; ibmq_casablanca)
- [Exponential suppression of bit or phase flip errors with repetitive error correction](https://arxiv.org/abs/2102.06132) (2021) - [[4,1,2]] on Superconducting circuit (Sycamore)
- [Comparative analysis of error mitigation techniques for variational quantum eigensolver implementations on IBM quantum system](https://arxiv.org/abs/2206.07907) (2022) - [[4,2,2]] on Superconducting circuit (ibmq_toronto)
- [Encoding a magic state with beyond break-even fidelity](https://arxiv.org/abs/2305.13581) (2023) - [[4,2,2]] on Superconducting circuit (ibm_peekskill)
- [End-to-End Quantum Simulation of a Chemical System](https://arxiv.org/abs/2409.05835) (2024) - [[4,2,2]] on Ion traps (H1-1), Error detection yielded a 3% rejection
rate and the use of teleportation flags was responsible for the additional 50% rejection rate.
- [Fault-Tolerant Implementation of the Deutsch-Jozsa Algorithm](https://arxiv.org/abs/2412.04791) (2024) - [[4,2,2]] on Ion traps (Aria-1), IonQ Aria-1 (25 qubits) via Amazon Braket; Deutsch-Jozsa algorithm on [[4,2,2]] logical qubits without ancillae, odd-parity runs discarded; statistical distance to the ideal output reduced by (88.7 +- 4.6)% on average over the four oracles, (60 +- 12)% for the worst; postselection ratio 0.950-0.958 (Table III); average 2Q fidelity 98.75% (IonQ calibration data); not reported: half life, circuit runtime, total physical gates, total two-qubit gates
- [Fault-Tolerant Operation and Materials Science with Neutral Atom Logical Qubits](https://arxiv.org/abs/2412.07670) (2024) - [[4,2,2]] on Neutral atoms, not reported: device name
- [Logical computation demonstrated with a neutral atom quantum processor](https://arxiv.org/abs/2411.11822) (2024) - [[4,1,2]], [[4,2,2]] on Neutral atoms, not reported: device name
- [Demonstration of High-Fidelity Entangled Logical Qubits using Transmons](https://arxiv.org/abs/2503.14472) (2025) - [[4,2,2]] on Superconducting circuit (ibm_kyiv), ibm_kyiv (plus preliminary ibm_marrakesh runs in Appendix F); logical Bell states in the [[4,2,2]] code: encode, idle up to 55 us with normalizer dynamical decoupling (RNXY4), unencode and measure, keeping only code-space bitstrings; average postselected fidelity 98.05% at zero delay and 84.87% after 55 us (10 qubit sets, two Bell states); beyond-breakeven claim vs the best physical Bell pair with dynamical decoupling; kept fraction only plotted (Fig. 6); not reported: postselection rate as a number, half life, circuit runtime, total physical gates, total two-qubit gates, two-qubit gate error
- [Demonstration of measurement-free universal fault-tolerant quantum computation](https://arxiv.org/abs/2506.22600) (2025) - [[4,1,2]], [[4,2,2]] on Ion traps, 16-qubit 40Ca+ trapped-ion device (no name printed); measurement-free logical state teleportation between two [[4,1,2]] blocks and logical H gate injected from a [[4,2,2]] block; error detection only at the final readout, with postselection; fidelities up to 93(2)% for teleportation and 95(3)% for the H gate; not reported: device name, postselection rate, number of ancillae, half life, circuit runtime, total physical gates, total two-qubit gates
- [Error detection without post-selection in adaptive quantum circuits](https://doi.org/10.48550/arXiv.2509.25326) (2025) - [[4,2,2]] on Ion traps (H2-2), Quantinuum H2-2, adaptive logical simulation, detected errors converted into random resets instead of post-selection, 4 ancilla qubits reused, qubit-reuse compilation, break-even for t<=6; 1000 shots
- [Benchmarking a machine-learning differential equations solver on a neutral-atom logical processor](https://arxiv.org/abs/2605.21276) (2026) - [[4,2,2]] on Neutral atoms, 87Rb tweezer array; quantum-kernel differential-equation solver run on physical qubits and on [[4,2,2]] logical qubits, with flag-based fault-tolerant |00>_L preparation and an extra ancilla for partially fault-tolerant non-Clifford gates; logical results postselected on detected errors; logical kernel median RMSE 0.094 vs 0.130 physical; not reported: device name, postselection rate, total number of qubits, half life, circuit runtime, total physical gates, total two-qubit gates
- [Velocity-Enabled Quantum Computing with Neutral Atoms](https://arxiv.org/abs/2603.15561) (2026) - [[4,2,2]] on Neutral atoms, 88Sr fine-structure qubits, operations on atoms moving at constant velocity; logical Bell state across two [[4,2,2]] blocks with 99.0(3)% fidelity (postselected, 10.6% of data discarded) vs 88.5(7)% for physical pairs; ZZZZ stabilizer measured mid-circuit with a flying ancilla (14% of shots discarded for wrong parity), two fly-by ancillas in the SI; 8-qubit cluster state with average stabilizer 0.830(4); not reported: device name, total number of qubits, half life, circuit runtime, total physical gates, total two-qubit gates

### Bacon-Shor Code

[Error Correction Zoo entry](https://errorcorrectionzoo.org/c/bacon_shor)

- [Fault-Tolerant Operation of a Quantum Error-Correction Code](https://arxiv.org/abs/2009.11482) (2020) - [[9,1,3]] on Ion traps, not reported: device name
- [Quantum teleportation of physical qubits into logical code-spaces](https://arxiv.org/abs/2009.06242) (2020) - [[9,1,3]] on Photons, not reported: device name
- [Creating entangled logical qubits in the heavy-hex lattice with topological codes](https://arxiv.org/abs/2404.15989) (2024) - [[4,1,2]], [[9,1,3]], [[16,1,4]] on Superconducting circuit (ibm_torino), ibm_torino (133 qubits); 3CX surface code on the heavy-hex vertex qubits and Bacon-Shor code on the link qubits, run together at d = 2, 3, 4 ([[n,k,d]] from the d x d grid, not printed); logical Bell state between the two codes by lattice surgery: 74.7 +- 0.5% at d = 3, T = 1 without postselection (CHSH 2.05), 93.7% at d = 2, T = 1 with postselection (CHSH 2.63); above threshold (fidelity falls with distance); MWPM decoder; postselection discards ambiguous matchings, yield only plotted (Fig. 5c); CZ error 0.54% mean, 0.38% median over the d = 4 pairs (IBM calibration, 11 Feb 2024); single-code |0> fidelity 99.4% at d = 2, T = 1 with postselection; d = 4 Bell-pair run (Fig. 3): 32 code qubits (16 per code), 39 stabilizer ancillas (15 for 3CX = d^2 - 1, 24 Bacon-Shor gauge ancillas = 2d(d - 1)) and 7 lattice-surgery ancillas (4 for XX, 3 for ZZ; the 4th ZZ ancilla is off the device); not reported: postselection rate as a number, half life, circuit runtime, total physical gates, total two-qubit gates
- [Logical computation demonstrated with a neutral atom quantum processor](https://arxiv.org/abs/2411.11822) (2024) - [[9,1,3]] on Neutral atoms, not reported: device name
- [Flexible quantum error correction in silicon](https://arxiv.org/abs/2612.31343) (2026) - [[9,1,3]] on Semiconductor spins, Exchange-only silicon processor, 54 quantum dots forming up to 18 triple-dot qubits; concatenated Shor code; logical error per round 0.02312(17) (correlated matching, average of both bases); round count read from the axis of Fig. 2b; one round takes 65.535 us; not reported: device name, postselection rate, number of ancillae, half life, circuit runtime, total number of qubits, total physical gates, total two-qubit gates

### Cluster State

[Error Correction Zoo entry](https://errorcorrectionzoo.org/c/cluster_state)

- [A quantum processor based on coherent transport of entangled atom arrays](https://arxiv.org/abs/2112.03923) (2021) - 1D with 12 qubits on Neutral atoms, not reported: device name

### Heavy-hexagon Code

[Error Correction Zoo entry](https://errorcorrectionzoo.org/c/heavy_hex)

- [Characterising the failure mechanisms of error-corrected quantum logic gates](https://arxiv.org/abs/2504.07258) (2025) - [[9,1,3]] on Superconducting circuit (ibm_marrakesh), IBM Marrakesh (156-qubit Heron r2); d = 3 heavy-hex subsystem code (9 data qubits, Fig. 1b; [[9,1,3]] not printed); improved syndrome circuits: 3.2 us per round (5.4 us with resets, 11.1 us originally); memory up to 9 rounds with logical fidelity per round 96% (|0>) and 97% (|+>) vs below 90% for the original circuit, 93.7-96.1% over a 70-hour run; stability experiment up to 14 rounds (Fig. 3); MWPM (PyMatching) with averaged calibration data, no post-selection; 10 measure qubits + 4 remnant flag qubits, qubit count from Fig. 5(f); fitted two-qubit error parameter 0.41% (noise model, not a gate benchmark); not reported: half life, circuit runtime, total physical gates, total two-qubit gates

### Post-selected PI Code

[Error Correction Zoo entry](https://errorcorrectionzoo.org/c/ampdamp_post_selected)

- [Demonstrating Noise-adapted Quantum Error Correction With Break-Even Performance](https://arxiv.org/abs/2603.04564) (2026) - [[3,1]] on Superconducting circuit (ibm_torino), IBM Torino; noise-adapted 3-qubit code for amplitude damping (codewords W state and |111>, no distance), called the 3-qubit code in the paper; three logical qubits run simultaneously, each with 3 data qubits and 2 ancillas (syndrome, recovery); repeated rounds up to 30 us apart, probabilistic recovery postselected on the ancilla each round; estimated logical T1 740 us vs 220 us average bare T1 (break-even claim for |0L> and |1L>); kept fraction only plotted (Fig. 8); not reported: number of rounds, postselection rate as a number, half life, circuit runtime, total physical gates, total two-qubit gates, two-qubit gate error

### Bivariate Bicycle Code

[Error Correction Zoo entry](https://errorcorrectionzoo.org/c/qcga)

- [Demonstration of low-overhead logical operations on a bivariate bicycle code](https://arxiv.org/abs/2612.22522) (2026) - [[18,4,4]] on Superconducting circuit, 36 frequency-tunable transmons with 108 tunable couplers; 4 logical qubits, circuit distance 3; memory error 5.83(9)% per logical qubit per cycle; transversal Cliffords add 1.17(21)% per logical qubit per gate (interleaved logical RB); shift automorphisms and fold-Hadamard average 6.69% per logical qubit per gate; logical fidelity bounds 64.1-78.0% (GHZ) and 68.6-77.0% (Bell); shots with leakage are discarded: 29.5% kept after 1 cycle, 0.32% after 6 (memory, Table S3); cycle 1,480 ns; average CZ fidelity 99.16% (simultaneous XEB); offline decoding; not reported: device name, half life, circuit runtime, total physical gates, total two-qubit gates

### Carbon Code

[Error Correction Zoo entry](https://errorcorrectionzoo.org/c/carbon)

- [Improved quantum processor logical error rates via correction and detection](https://www.nature.com/articles/s41586-026-10628-y) (2026) - [[12,2,4]] on Ion traps, Carbon = [[12,2,4]] self-dual CSS code, concatenation of [[4,2,2]] and [[6,2,2]] (Knill C4/C6 scheme); threshold ~3%, rate 1/6 at d=4; Quantinuum H2 trapped-ion QCCD; repeated error correction (up to 3 rounds) combining correction + detection with pre- and post-selection; measured logical error 0.017% (1 round), 0.3% (2 rounds), 0.5% (3 rounds), ~0.006% per-round fit in Table 1; 4.7x-800x gain over physical baselines; two-qubit gate count is reported only per round (98 CNOTs/round, >100 physical CNOTs per EC cycle), no per-experiment total tabulated; carbon experiments from arXiv:2404.02280

### GSE Code

[Error Correction Zoo entry](https://errorcorrectionzoo.org/c/fermions_into_qubits)

- [Mid-Circuit Measurements for Clifford Noise Reduction in Hamiltonian Simulations](https://arxiv.org/abs/2605.06792) (2026) - [[6,3,2]] on Ion traps, Barium development system similar to the IonQ Tempo line (up to 40 qubits); Trotterized fermionic simulation in the [[6,3,2]] Generalized Superfast Encoding error-detecting code with Clifford noise reduction (CliNR): one resource-state stabilizer measured mid-circuit and a second with its ancilla read at the end, shots rejected on failed checks; TVD 0.0125 (physical) to 0.0059 at best (54% lower); only the mid-circuit-measured version beats the physical circuit significantly; qubits and gates from Table I (representative compiled widths, largest 26 qubits, 559 gates, 58 ZZ); median two-qubit DRB fidelity ~99.5% (IonQ characterization of its primary systems); not reported: device name, postselection rate, number of ancillae, half life, circuit runtime

## Magic State

Magic states are crucial non-Clifford quantum states that enable universal fault-tolerant quantum computation. The main magic states used in experiments are:

- T-gate: $T = \frac{1}{\sqrt{2}}\left(|0\rangle + e^{i\pi/4}|1\rangle\right)$
- Hadamard: $H = \cos(\pi/8)|0\rangle + \sin(\pi/8)|1\rangle$
- M: $M = \cos(\theta/2)|0\rangle + e^{i\pi/4}\sin(\theta/2)|1\rangle$ with $\theta = \cos^{-1}(1/\sqrt{3})$
- CZ: $CZ = \frac{1}{\sqrt{3}}\left(|00\rangle + |10\rangle + |01\rangle\right)$

### Preparation

#### Magic State: |H>

- [Fault-Tolerant Operation of a Quantum Error-Correction Code](https://arxiv.org/abs/2009.11482) (2020) - on Ion traps, QEC code: Bacon-Shor, magic state: |H>, fidelity: 0.972-12+12, acceptance rate: 100%
- [Demonstration of fault-tolerant universal quantum gate operations](https://doi.org/10.1038/s41586-022-04721-1) (2021) - on Ion traps, QEC code: Steane, magic state: |H>, fidelity: 0.994-14+5, acceptance rate: 13.7%
- [Logical Magic State Preparation with Fidelity beyond the Distillation Threshold on a Superconducting Quantum Processor](https://doi.org/10.1103/PhysRevLett.131.210603) (2023) - on Superconducting qubits, QEC code: Surface code, magic state: |H>, fidelity: 0.9090-9+9, acceptance rate: 73.41%
- [Magic State Injection on IBM Quantum Processors Above the Distillation Threshold](https://arxiv.org/abs/2412.01446) (2024) - on Superconducting qubits, QEC code: Surface code, magic state: |H>, fidelity: 0.8806-2+2, acceptance rate: 36.3%
- [Scaling and logic in the color code on a superconducting quantum processor](https://arxiv.org/abs/2412.14256) (2024) - on Superconducting qubits, QEC code: Steane, magic state: |H>, fidelity: 0.9959-37+38, acceptance rate: 74.6%, Post-selected logical state tomography measurements
- [Magic gates below the color code threshold](https://arxiv.org/abs/2612.27134) (2026) - on Ion traps, QEC code: Steane, magic state: |H>, fidelity: 0.999923, acceptance rate: 77.86%, Quantinuum Helios; distance-3 |H>_L (Clifford-equivalent to |T>_L) prepared with a flagged circuit, measured by kickback tomography: no error in the 38,929 shots kept out of 50,000, so the fidelity is a lower bound (error < 7.7e-5, one-sided 95% confidence, rule of three)
#### Magic State: |T>

- [Logical-qubit operations in an error-detecting surface code](https://doi.org/10.1038/s41567-021-01423-9) (2021) - on Superconducting qubits, QEC code: Surface code, magic state: |T>, fidelity: 0.966, acceptance rate: <25%
- [Realization of real-time fault-tolerant quantum error correction](https://doi.org/10.1103/PhysRevX.11.041058) (2021) - on Ion traps, QEC code: Steane, magic state: |T>, fidelity: 0.978-6+6, acceptance rate: 100%
- [Logical Magic State Preparation with Fidelity beyond the Distillation Threshold on a Superconducting Quantum Processor](https://doi.org/10.1103/PhysRevLett.131.210603) (2023) - on Superconducting qubits, QEC code: Surface code, magic state: |T>, fidelity: 0.8771-9+9, acceptance rate: 73.41%
- [Scaling and logic in the color code on a superconducting quantum processor](https://arxiv.org/abs/2412.14256) (2024) - on Superconducting qubits, QEC code: Steane, magic state: |T>, fidelity: 0.9992-15+3, acceptance rate: 75.2%, Post-selected logical state tomography measurements
- [Magic state cultivation on a superconducting quantum processor](https://doi.org/10.48550/arXiv.2512.13908) (2025) - on Superconducting qubits, QEC code: Steane code to d=5 (grafted) Surface code, magic state: |T>, fidelity: 0.9999-1+1, acceptance rate: 8%, Willow processor, fault-tolerant logical Hadamard measurement projects onto |T> axis, kickback tomography characterization, 40x improvement over injection, decoded with Tesseract, error scales as p^3, RL-calibrated, includes 3 QEC cycles + 2 cultivation rounds
#### Magic State: |CZ>

- [Encoding a magic state with beyond break-even fidelity](https://arxiv.org/abs/2305.13581) (2023) - on Superconducting qubits, QEC code: Surface code, magic state: |CZ>, fidelity: 0.9877-11+11, acceptance rate: 17%
#### Magic State: |M>

- [Experimental Demonstration of Logical Magic State Distillation](https://arxiv.org/abs/2412.15165) (2024) - on Neutral atoms, QEC code: Steane, magic state: |M>, fidelity: 0.994-4+3, acceptance rate: 1%
### Distillation

#### Protocol: 4 to 2

- [Experimental purification of two-atom entanglement](https://doi.org/10.1038/nature05146) (2006) - on Ion traps, protocol: 4 to 2, fidelity: 0.629-15+15, 9Be+ atomic ion qubits. Distillation: Two noisy entangled pairs were created and distilled into one higher-fidelity pair available for further use. Unpurified fidelity of 0.614 +- 0.0015, and a purified fidelity of 0.629 +- 0.0015
#### Protocol: 5 to 1

- [Experimental Demonstration of Logical Magic State Distillation](https://arxiv.org/abs/2412.15165) (2024) - on Neutral atoms, QEC code: Steane, magic state: |M>, fidelity: 0.994-4+3, acceptance rate: 1%
### Code Switching

- [Experimental fault-tolerant code switching](https://doi.org/10.1038/s41567-024-02727-2) (2024) - on Ion traps, QEC code: Steane -> [[10,1,2]], magic state: |T>, fidelity: 0.963-4+4, acceptance rate: 19%
- [Experimental demonstration of high-fidelity logical magic states from code switching](https://doi.org/10.48550/arXiv.2506.14169) (2025) - on Ion traps, QEC code: [[15 ->1,3]], Steane, magic state: |T>, fidelity: 0.99949-27+27, acceptance rate: 82.58%
## Entangled State Error

### Ion traps

- [Deterministic entanglement of two trapped ions](https://arxiv.org/abs/quant-ph/9806012) (1998) - 0.3 on Ion traps, Bell state error
- [Experimental Entanglement of Four Particles](https://www.nature.com/articles/35005011) (2000) - 0.17 on Ion traps, entangled state error
- [Experimental Violation of a Bell's Inequality with Efficient Detection](https://www.nature.com/articles/35057215) (2001) - 0.1 on Ion traps, Bell state error
- [Experimental demonstration of a robust, high-fidelity geometric two ion-qubit phase gate](https://www.nature.com/articles/nature01492) (2003) - 0.03 on Ion traps, Bell state error
- [Robust entanglement](https://doi.org/10.1007/s00340-005-1917-z) (2005) - 0.04 on Ion traps, Bell state error
- [Towards Fault-Tolerant Quantum Computing with Trapped Ions](https://arxiv.org/abs/0803.2798) (2008) - 0.007 on Ion traps, Mølmer-Sørensen gate error
- [High-fidelity quantum logic gates using trapped-ion hyperfine qubits](https://arxiv.org/abs/1512.04600) (2015) - 0.0008 on Ion traps, two-qubit gate error
- [High-Fidelity Universal Gate Set for $^9$Be$^+$ Ion Qubits](https://arxiv.org/abs/1604.00032) (2016) - 0.0005 on Ion traps, two-qubit gate error
- [Scalable, high-fidelity all-electronic control of trapped-ion qubits](https://arxiv.org/abs/2407.07694) (2024) - 0.0003 on Ion traps, Two-qubit maximally entangled states
- [Helios: A 98-qubit trapped-ion quantum computer](https://doi.org/10.48550/arXiv.2511.05465) (2025) - 0.00079 on Ion traps, 2.5(1)×10−5  for single-qubit gates, 7.9(2)×10−4 for two-qubit gates, and 4.8(6)×10−4 for state preparation and measurement
- [Trapped-ion two-qubit gates with > 99.99% fidelity without ground-state cooling](https://doi.org/10.48550/arXiv.2510.17286) (2025) - 8.4e-05 on Ion traps, 8.4(7)e−5, without the use of ground-state cooling%. <=5e−4 for ions with average phonon occupation numbers of up to n = 9.4(3) on the gate mode

### Superconducting circuits

- [Measurement of the Entanglement of Two Superconducting Qubits via State Tomography](https://www.science.org/doi/10.1126/science.1130886) (2006) - 0.13 on Superconducting circuits, entangled Bell state error
- [Demonstration of Two-Qubit Algorithms with a Superconducting Quantum Processor](https://arxiv.org/abs/0903.2030) (2009) - 0.05 on Superconducting circuits, entangled state error
- [Complete universal quantum gate set approaching fault-tolerant thresholds with superconducting qubits](https://arxiv.org/abs/1202.5344) (2012) - 0.02 on Superconducting circuits, CNOT gate error
- [Logic gates at the surface code threshold: Superconducting qubits poised for fault-tolerant quantum computing](https://arxiv.org/abs/1402.4848) (2014) - 0.006 on Superconducting circuits, CZ gate error
- [Procedure for systematically tuning up crosstalk in the cross resonance gate](https://arxiv.org/abs/1603.04821) (2016) - 0.009 on Superconducting circuits, cross resonance gate error
- [Programming a quantum computer with quantum instructions](https://arxiv.org/abs/2001.08838) (2020) - 0.003 on Superconducting circuits, controlled-phase gate error
- [24 days-stable CNOT-gate on fluxonium qubits with over 99.9% fidelity](https://doi.org/10.48550/arXiv.2407.15783) (2024) - 0.0006 on Superconducting circuits, CNOT-phase gate error between two fluxonium qubits

### Neutral atoms

- [Demonstration of a neutral atom controlled-NOT quantum gate](https://arxiv.org/abs/0907.5552) (2009) - 0.27 on Neutral atoms, CNOT gate error
- [Entanglement of two individual neutral atoms using Rydberg blockade](https://arxiv.org/abs/0908.0454) (2009) - 0.25 on Neutral atoms, entangled state error
- [Rydberg-blockade controlled-not gate and entanglement in a two-dimensional array of neutral-atom qubits](https://journals.aps.org/pra/abstract/10.1103/PhysRevA.92.022336) (2015) - 0.21 on Neutral atoms, post-selected entanglement error on X operation conditioned on the control qubit being in state |0〉
- [Parallel implementation of high-fidelity multi-qubit gates with neutral atoms](https://arxiv.org/abs/1908.06101) (2019) - 0.03 on Neutral atoms, CZ gate error
- [High-Fidelity Entanglement and Detection of Alkaline-Earth Rydberg Atoms](https://arxiv.org/abs/2001.04455) (2020) - 0.01 on Neutral atoms, Bell state error, SPAM-corrected
- [Multi-qubit entanglement and algorithms on a neutral-atom quantum computer](https://doi.org/10.1038/s41586-022-04603-6) (2021) - 0.073 on Neutral atoms, Cs, Bell state error, raw, optimized pair: fidelity 92.7(1.3)% (~95.5% SPAM-corrected); average over connected pairs 90%
- [Erasure conversion in a high-fidelity Rydberg quantum simulator](https://arxiv.org/abs/2305.03406) (2023) - 0.002 on Neutral atoms, Rydberg entangling operation error
- [High-fidelity parallel entangling gates on a neutral-atom quantum computer](https://doi.org/10.1038/s41586-023-06481-y) (2023) - 0.005 on Neutral atoms, Rb, CZ gate
- [A universal neutral-atom quantum computer with individual optical addressing and non-destructive readout](https://doi.org/10.48550/arXiv.2408.08288) (2024) - 0.0066 on Neutral atoms, Cs, CZ gate
- [Benchmarking and Fidelity Response Theory of High-Fidelity Rydberg Entangling Gates](https://doi.org/10.1103/PRXQuantum.6.010331) (2024) - 0.0029 on Neutral atoms, Sr, CZ gate
- [High-fidelity universal gates in the 171Yb ground state nuclear spin qubit](https://doi.org/10.48550/arXiv.2411.11708) (2024) - 0.006 on Neutral atoms, Yb, CZ gate
- [Spectroscopy and Modeling of 171Yb Rydberg States for High-Fidelity Two-Qubit Gates](https://doi.org/10.1103/PhysRevX.15.011009) (2024) - 0.006 on Neutral atoms, Yb, CZ gate
- [High-fidelity entanglement and coherent multi-qubit mapping in an atom array](https://arxiv.org/abs/2506.13632) (2025) - 0.0063 on Neutral atoms, Yb, metastable nuclear-spin CZ gate (global RB), raw 99.37(7)%; 99.51(6)% with erasure decay detection, 99.78(4)% with loss detection
- [Benchmarking a machine-learning differential equations solver on a neutral-atom logical processor](https://arxiv.org/abs/2605.21276) (2026) - 0.013 on Neutral atoms, Rb, CZ gate (randomized benchmarking), value is the median over pairs and time 98.7(2)%; best pair 99.4(4)%
- [High-Fidelity Universal Quantum Gates in a Cryogenic Atom Array](https://arxiv.org/abs/2610.40329) (2026) - 0.0024 on Neutral atoms, Cs, cryogenic array, CZ gate raw fidelity 99.76(8)%; single-qubit gate 99.970(2)%
- [High-fidelity entangling gates and nonlocal circuits with neutral atoms](https://arxiv.org/abs/2604.25987) (2026) - 0.00146 on Neutral atoms, Rb, CZ gate, 99.854(4)% raw / 99.941(3)% loss-postselected, stable >10h
- [High-fidelity neutral atom gates leveraging low-rank Hessian optimization](https://arxiv.org/abs/2606.05060) (2026) - 0.0041 on Neutral atoms, Yb, metastable nuclear-spin CZ gate (optimal control), raw fidelity 0.9959(2); 0.99902(7) after postselection on no detected loss
- [Velocity-Enabled Quantum Computing with Neutral Atoms](https://arxiv.org/abs/2603.15561) (2026) - 0.0126 on Neutral atoms, Sr, CZ gate (stabilizer state benchmarking), raw 98.74(5)% (Fig. 1f); 99.86(4)% with delayed erasure by state-resolved detection

### Semiconductor spins

- [Fidelity benchmarks for two-qubit gates in silicon](https://doi.org/10.1038/s41586-019-1197-0) (2018) - 0.02 on Semiconductor spins, average controlled-rotation gate error
- [Fast universal quantum control above the fault-tolerance threshold in silicon](https://arxiv.org/abs/2108.02626) (2021) - 0.005 on Semiconductor spins, CNOT gate
- [Quantum logic with spin qubits crossing the surface code threshold](https://www.nature.com/articles/s41586-021-04273-w) (2021) - 0.0035 on Semiconductor spins, CZ gate
- [Grover's algorithm in a four-qubit silicon processor above the fault-tolerant threshold](https://arxiv.org/abs/2404.08741) (2024) - 0.0035 on Semiconductor spins, Phosphorus nuclear spins, CZ gate (best pair, interleaved RB) 99.65 ± 0.35%; 99.49 ± 0.39% and 99.32 ± 0.22% for the other pairs; 3-qubit GHZ fidelity 96.2 ± 0.5%
- [An 11-qubit atom processor in silicon](https://doi.org/10.48550/arXiv.2506.03567) (2025) - 0.001 on Semiconductor spins, Phosphorus atoms, nuclear CZ gate fidelity of 99.90(4)%
- [Demonstration of quantum error detection in a silicon quantum processor](https://arxiv.org/abs/2509.24766) (2025) - 0.0224 on Semiconductor spins, Phosphorus nuclear spins, CZ gate (interleaved RB), value is the average over all six pairs 97.76(0.42)%; best pair 99.65(1.06)% (pair not named), per-pair range 95.11-99.65%; Bell state 93.4(0.5)%, 4-qubit GHZ 88.5(2.3)%

### Photons

- [Deterministic and reconfigurable graph state generation with a single solid-state quantum emitter](https://arxiv.org/abs/2410.23518) (2024) - 0.2 on Photons, Single quantum-dot emitter, Bell state error between two successive photons (state tomography): best fidelity 0.80 ± 0.04

## Qubit Count

### Ion traps

- [Experimental Demonstration of a Controlled-NOT Quantum Gate](https://arxiv.org/abs/quant-ph/9806012) (1998) - 2 qubits on Ion traps
- [Experimental Entanglement of Four Particles](https://www.nature.com/articles/35005011) (2000) - 4 qubits on Ion traps
- [14-qubit entanglement: creation and coherence](https://arxiv.org/abs/1009.6126) (2010) - 14 qubits on Ion traps
- [Observation of Entangled States of a Fully Controlled 20-Qubit System](https://arxiv.org/abs/1711.11092) (2017) - 20 qubits on Ion traps
- [Controlling two-dimensional Coulomb crystals of more than 100 ions in a monolithic radio-frequency trap](https://arxiv.org/abs/2302.00565) (2023) - 100 qubits on Ion traps
- [Helios: A 98-qubit trapped-ion quantum computer](https://doi.org/10.48550/arXiv.2511.05465) (2025) - 98 qubits on Ion traps, Barium hyperfine qubits

### Superconducting circuit

- [Measurement of the Entanglement of Two Superconducting Qubits via State Tomography](https://www.science.org/doi/10.1126/science.1130886) (2006) - 2 qubits on Superconducting circuit
- [Implementing a strand of a scalable fault-tolerant quantum computing fabric](https://doi.org/10.1038/ncomms5015) (2013) - 3 qubits on Superconducting circuit
- [Logic gates at the surface code threshold: Superconducting qubits poised for fault-tolerant quantum computing](https://arxiv.org/abs/1402.4848) (2014) - 5 qubits on Superconducting circuit
- [Quantum supremacy using a programmable superconducting processor](https://www.nature.com/articles/s41586-019-1666-5) (2019) - 53 qubits on Superconducting circuit
- [Evidence for the utility of quantum computing before fault tolerance](https://www.nature.com/articles/s41586-023-06096-3) (2023) - 127 qubits on Superconducting circuit

### Neutral atoms

- [Entanglement of two individual neutral atoms using Rydberg blockade](https://arxiv.org/abs/0908.0454) (2009) - 2 qubits on Neutral atoms
- [An atom-by-atom assembler of defect-free arbitrary 2d atomic arrays](https://arxiv.org/abs/1607.03042) (2016) - 50 qubits on Neutral atoms
- [Probing many-body dynamics on a 51-atom quantum simulator](https://arxiv.org/abs/1707.04344) (2017) - 51 qubits on Neutral atoms
- [Defect-free assembly of 2D clusters of more than 100 single-atom quantum systems](https://arxiv.org/abs/1902.00284) (2019) - 111 qubits on Neutral atoms
- [Quantum Phases of Matter on a 256-Atom Programmable Quantum Simulator](https://arxiv.org/abs/2012.12281) (2020) - 256 qubits on Neutral atoms
- [In-situ equalization of single-atom loading in large-scale optical tweezers arrays](https://arxiv.org/abs/2207.06500) (2022) - 324 qubits on Neutral atoms
- [A tweezer array with 6100 highly coherent atomic qubits](https://arxiv.org/abs/2403.12021) (2024) - 6100 qubits on Neutral atoms, Not rearranged
- [AI-Enabled Rapid Assembly of Thousands of Defect-Free Neutral Atom Arrays with Constant-time-overhead](https://doi.org/10.48550/arXiv.2412.14647) (2024) - 2024 qubits on Neutral atoms, Defect-free 2D and 3D atom arrays
- [Rearrangement of individual atoms in a 2000-site optical-tweezer array at cryogenic temperatures](https://doi.org/10.1103/PhysRevApplied.22.024073) (2024) - 2088 qubits on Neutral atoms, Cryogenic environment at 6K
- [Continuous operation of a coherent 3,000-qubit system](https://arxiv.org/abs/2506.20660) (2025) - 3000 qubits on Neutral atoms, Rb; continuous operation: array of over 3,000 atoms maintained for more than 2 hours, reloading 300,000 atoms per second (over 30,000 initialized qubits per second)
- [High-efficiency loading of 2,400 Ytterbium atoms in optical tweezer arrays](https://doi.org/10.48550/arXiv.2512.19795) (2025) - 2400 qubits on Neutral atoms, 2400 Yb-174 atoms in optical tweezer arrays, loading efficiency of 83.5(1)%, imaging fidelity 99.3(1)%
- [Trapping 11,000 Atoms in a Tweezer Array Generated by a Single Metasurface](https://arxiv.org/abs/2606.02715) (2026) - 11000 qubits on Neutral atoms, Not rearranged; ~11,022 Rb atoms loaded per shot across 18,225 sites (135x135), 60.5% filling, generated by a single ~2 cm metasurface outside the vacuum cell

### Semiconductor spins

- [A programmable two-qubit quantum processor in silicon](https://arxiv.org/abs/1708.04214) (2017) - 2 qubits on Semiconductor spins
- [A four-qubit germanium quantum processor](https://doi.org/10.1038/s41586-021-03332-6) (2020) - 4 qubits on Semiconductor spins
- [Universal control of a six-qubit quantum processor in silicon](https://arxiv.org/abs/2202.09252) (2022) - 6 qubits on Semiconductor spins
- [An 11-qubit atom processor in silicon](https://doi.org/10.48550/arXiv.2506.03567) (2025) - 11 qubits on Semiconductor spins, Phosphorus atoms

### NV centers

- [A Ten-Qubit Solid-State Spin Register with Quantum Memory up to One Minute](https://doi.org/10.1103/PhysRevX.9.031045) (2019) - 10 qubits on NV centers

## Physical Qubits

### Superconducting circuit

- [Coherent control of macroscopic quantum states in a single-Cooper-pair box](https://arxiv.org/abs/cond-mat/9904003v1) (1999) - Cooper-pair box, T1: 2e-09s on Superconducting circuit
- [Charge echo in a Cooper-pair box](https://arxiv.org/abs/cond-mat/0111402) (2001) - Cooper-pair box, T1: 9e-09s, T2: 5e-09s on Superconducting circuit
- [Manipulating the Quantum State of an Electrical Circuit](https://arxiv.org/abs/cond-mat/0205343) (2002) - Quantronium, T1: 1e-06s, T2: 8e-07s on Superconducting circuit
- [Coherent Quantum Dynamics of a Superconducting Flux Qubit](https://arxiv.org/abs/cond-mat/0305461) (2003) - Flux qubit, T1: 1e-06s, T2: 2e-08s on Superconducting circuit
- [Dephasing of a superconducting qubit induced by photon noise](https://arxiv.org/abs/cond-mat/0512428) (2005) - Flux qubit, T1: 5e-06s, T2: 5e-06s on Superconducting circuit
- [Controlling the spontaneous emission of a superconducting transmon qubit](https://arxiv.org/abs/0803.4490) (2008) - Transmon, T1: 4e-06s, T2: 2e-06s on Superconducting circuit
- [Measurement of the decay of Fock states in a superconducting quantum circuit](https://arxiv.org/abs/0808.3279) (2008) - Fock (2D), T1: 3e-06s, T2: 6e-06s on Superconducting circuit
- [Fluxonium: single Cooper pair circuit free of charge offsets](https://arxiv.org/abs/0906.0831) (2009) - Fluxonium, T2: 3.5e-07s on Superconducting circuit
- [Dynamical decoupling and noise spectroscopy with a superconducting flux qubit](https://arxiv.org/abs/1101.4707) (2011) - Flux qubit, T1: 1.2e-05s, T2: 2.3e-05s on Superconducting circuit
- [Observation of high coherence in Josephson junction qubits measured in a three-dimensional circuit QED architecture](https://arxiv.org/abs/1105.4652) (2011) - Transmon (3D), T1: 7e-05s, T2: 1.5e-05s on Superconducting circuit
- [Superconducting qubit in waveguide cavity with coherence time approaching 0.1ms](https://arxiv.org/abs/1202.5533) (2012) - Transmon (3D), T1: 7e-05s, T2: 9.5e-05s on Superconducting circuit
- [Improved superconducting qubit coherence using titanium nitride](https://arxiv.org/abs/1303.4071) (2013) - Transmon, T1: 7e-05s, T2: 7e-05s on Superconducting circuit
- [Coherent suppression of electromagnetic dissipation due to superconducting quasiparticles](https://www.nature.com/articles/nature13017) (2014) - Fluxonium (3D), T1: 0.001s, T2: 2e-05s on Superconducting circuit
- [Thermal and Residual Excited-State Population in a 3D Transmon Qubit](https://arxiv.org/abs/1412.2772) (2014) - Transmon (3D), T1: 0.0001s, T2: 0.0002s on Superconducting circuit
- [The Flux Qubit Revisited to Enhance Coherence and Reproducibility](https://arxiv.org/abs/1508.06299) (2015) - C-sh. flux qubit, T1: 4e-05s, T2: 8.5e-05s on Superconducting circuit
- [A Schrodinger Cat Living in Two Boxes](https://arxiv.org/abs/1601.05505) (2016) - Fock (3D), T1: 0.004s, T2: 0.001s on Superconducting circuit
- [Demonstrating Quantum Error Correction that Extends the Lifetime of Quantum Information](https://arxiv.org/abs/1602.04768v1) (2016) - Cat encoding, T1: 0.00015s on Superconducting circuit, The enhanced lifetime of the encoded information is 320µs without any post-selection.
- [Demonstration of quantum error correction and universal gate set on a binomial bosonic logical qubit](https://arxiv.org/abs/1805.09072) (2018) - Binomial encoding, T1: 0.0001s, T2: 0.0001s on Superconducting circuit, The corrected logical qubit has a lifetime 2.8 times longer than that of its uncorrected counterpart.
- [Fault-tolerant detection of a quantum error](https://arxiv.org/abs/1803.00102) (2018) - Fock (3D), T1: 0.0011s, T2: 0.0014s on Superconducting circuit
- [The high-coherence fluxonium qubit](https://arxiv.org/abs/1810.11006) (2018) - Fluxonium (3D), T1: 0.0002s, T2: 0.0003s on Superconducting circuit
- [Exponential suppression of bit-flips in a qubit encoded in an oscillator](https://doi.org/10.1038/s41567-020-0824-x) (2019) - Cat encoding, T1: 0.001s on Superconducting circuit
- [Manufacturing low dissipation superconducting quantum processors](https://doi.org/10.48550/arXiv.1901.08042) (2019) - Transmon, T1: 7.6e-05s on Superconducting circuit, an average T_1=76+/-13 μs across 24 qubits with the best qubits having T1>=110 μs
- [One Hundred Second Bit-Flip Time in a Two-Photon Dissipative Oscillator](https://doi.org/10.1103/PRXQuantum.4.020350) (2022) - Cat encoding, T1: 127.0s on Superconducting circuit
- [Autoparametric resonance extending the bit-flip time of a cat qubit up to 0.3 s](https://doi.org/10.1103/PhysRevX.14.021019) (2023) - Cat encoding, T1: 0.3s on Superconducting circuit
- [Quantum control of a cat-qubit with bit-flip times exceeding ten seconds](https://doi.org/10.1038/s41586-024-07294-3) (2023) - Cat encoding, T1: 15.0s, T2: 5e-07s on Superconducting circuit
- [High-coherence fluxonium qubits manufactured with a wafer-scale-uniformity process](https://doi.org/10.1103/PhysRevApplied.23.044064) (2024) - Fluxonium, T1: 0.001168s, T2: 0.000943s on Superconducting circuit, T1 & T2 for their best device, with a qubit frequency f01 = 197 MHz
- [Methods to achieve near-millisecond energy relaxation and dephasing times for a superconducting transmon qubit](https://doi.org/10.48550/arXiv.2407.18778) (2024) - Transmon, T1: 0.000425s, T2: 0.000541s on Superconducting circuit, Qubit frequency 2.9 GHz; T1 median 425 us, max 666 +/- 33 us; T2echo median 541 us, max 1057 +/- 138 us
- [Passive quantum error correction of photon loss at breakeven](https://arxiv.org/abs/2510.19794) (2025) - Binomial encoding, T2: 0.000196s on Superconducting circuit, Passive QEC of photon loss; T2 = logical qubit coherence time (process-fidelity lifetime) 196 ± 1 µs over the last four days vs 186 ± 1 µs for the Fock {0,1} encoding (about 5% beyond breakeven), 191 ± 1 µs averaged over the whole data set; not reported: T1
- [High-fidelity single qubit gates enabled by high-coherence transmons in the charge sensitive regime](https://arxiv.org/abs/2612.10217) (2026) - Transmon, T1: 0.00272s, T2: 0.00266s on Superconducting circuit, Tantalum-on-silicon, best of 14 qubits (Q1, 1.33 GHz): T1 average 2.72 ± 0.60 ms, max 4.58 ± 0.22 ms; T2 = Hahn echo average 2.66 ± 0.76 ms, max 4.60 ± 0.44 ms; T2* average 0.27 ± 0.13 ms; averages over all qubits: T1 1.15 ms (14 qubits), T2 echo 0.90 ms (12 qubits); single-qubit gate error down to 1.24e-5
- [Silicon dioxide-based Josephson junctions in superconducting qubits](https://arxiv.org/abs/2612.10230) (2026) - Transmon, T1: 0.00252s, T2: 0.00082s on Superconducting circuit, Tantalum-on-silicon with Al/SiO2/Al junctions, best of 12 qubits (Q1, 1.31 GHz): T1 average 2.52 ± 0.32 ms, max 3.42 ± 0.12 ms; T2 = Hahn echo average 0.82 ± 0.24 ms, max 1.56 ± 0.06 ms; T2* average 0.20 ± 0.08 ms; averages over the 12 qubits: T1 0.86 ms, T2 echo 0.53 ms

### Neutral atoms

- [Analysis of dephasing mechanisms in a standing wave dipole trap](https://arxiv.org/abs/quant-ph/0410037) (2004) - Hyperfine, T2: 0.1462s on Neutral atoms, Clock states |F=4,mF=0>, |F=3,mF=0> in a standing-wave dipole trap at U0 = 0.04 mK (Table II): T2 = irreversible dephasing time T2' = 146.2 ± 6.6 ms (spin echo), T2* = 18.9 ± 1.7 ms; not reported: measured T1; 220 s is a theoretical estimate from the Raman scattering rate (Eq. 63)
- [Fast Quantum State Control of a Single Trapped Neutral Atom](https://doi.org/10.1103/PhysRevA.75.040301) (2006) - Hyperfine, T1: 3.0s, T2: 0.034s on Neutral atoms, Spin-echo, dephasing time of 370µs. T1=trap lifetime in the absence of any near-resonant light
- [2000-times repeated imaging of strontium atoms in clock-magic tweezer arrays](https://doi.org/10.1103/PhysRevLett.122.173201) (2018) - Hyperfine, T1: 420.0s on Neutral atoms
- [A quantum processor based on coherent transport of entangled atom arrays](https://arxiv.org/abs/2112.03923) (2021) - Hyperfine, T1: 4.0s, T2: 1.5s on Neutral atoms
- [Multi-qubit entanglement and algorithms on a neutral-atom quantum computer](https://doi.org/10.1038/s41586-022-04603-6) (2021) - Hyperfine, T1: 4.0s, T2: 1.0s on Neutral atoms, T2 using a XY8 pulse
- [A tweezer array with 6100 highly coherent atomic qubits](https://arxiv.org/abs/2403.12021) (2024) - Hyperfine, T1: 119.0s, T2: 12.6s on Neutral atoms
- [A Continuously Reloaded Alkali-Alkaline-Earth Atom Array](https://arxiv.org/abs/2612.19591) (2026) - Nuclear spin, T2: 15.7s on Neutral atoms, 171Yb nuclear spin (1S0, F = 1/2) in a dual-species 171Yb-87Rb tweezer array; T2 = 15.7(11) s with XY8 decoupling while the Rb trap and imaging light are on, 15.7(9) s in the dark, 0.886(15) s with the Yb trap light on; not reported: T1; the atom survival lifetime is 210(16) s
- [Spin-Cat Qubit with Biased Noise in an Optical Tweezer Array](https://arxiv.org/abs/2602.22883) (2026) - Spin-cat, T1: 26.0s, T2: 0.094s on Neutral atoms, 173Yb nuclear spin I = 5/2, spin-cat qubit on mF = ±5/2: T2 = Ramsey T2* = 94(10) ms; T1 = 26 (+36/-10) s for mF = -5/2 at near-zero field; single-Clifford gate fidelity 0.961(5), noise bias 18 (+132/-11)

### Ion traps

- [Long-Lived Qubit Memory Using Atomic Ions](https://doi.org/10.1103/PhysRevLett.95.060502) (2005) - 2s2S1/2 F=1, mF=1 and F=2, mF=2, T2: 14.7s on Ion traps
- [High-Fidelity Preparation, Gates, Memory, and Readout of a Trapped-Ion Quantum Bit](https://doi.org/10.1103/PhysRevLett.113.220501) (2014) - Hyperfine atomic-clock states, T2: 50.0s on Ion traps
- [Single-qubit quantum memory exceeding ten-minute coherence time](https://doi.org/10.1038/s41566-017-0007-1) (2017) - S1/2 mF=0 hyperfine levels, T2: 667.0s on Ion traps
- [Single ion qubit with estimated coherence time exceeding one hour](https://doi.org/10.1038/s41467-020-20330-w) (2020) - S1/2 mF=0 hyperfine levels, T2: 5500.0s on Ion traps
- [Single-ion logical qubit with strongly biased errors](https://arxiv.org/abs/2612.23715) (2026) - Spin-cat, T2: 0.000131s on Ion traps, 40Ca+ spin-5/2 cat qubit on mJ = ±5/2 of the metastable D5/2 level; T2 = T2* = 131(2) µs, limited by magnetic-field noise; repeated autonomous correction of amplitude errors by sympathetic cooling, below break-even; entangling-gate error biases (erasure fraction 0.961(1), erasure bias about 1000) are projected from single-ion scattering data, no gate was run; not reported: measured T1; the D5/2 natural lifetime of 1.168 s is cited from earlier work

### Semiconductor

- [A Semiconductor Nanowire-Based Superconducting Qubit](https://arxiv.org/abs/1503.08339) (2015) - Gatemon, T1: 8e-07s, T2: 1e-06s on Semiconductor
- [Gatemon Benchmarking and Two-Qubit Operation](https://arxiv.org/abs/1512.09195) (2015) - Gatemon, T1: 3e-06s on Semiconductor
- [Evolution of Nanowire Transmons and Their Quantum Coherence in Magnetic Field](https://arxiv.org/abs/1711.07961) (2017) - Gatemon, T1: 1e-05s on Semiconductor

### NV centers

- [One-second coherence for a single electron spin coupled to a multi-qubit nuclear-spin environment](https://doi.org/10.1038/s41467-018-04916-z) (2018) - e spin, T1: 3600.0s, T2: 1.58s on NV centers

### Graphene

- [Quantum coherent control of a hybrid superconducting circuit made with graphene-based van der Waals heterostructures](https://arxiv.org/abs/1809.05215) (2018) - Gatemon, T1: 5e-08s on Graphene

### Semiconductor spins

- [Simultaneous High-Fidelity Single-Qubit Gates in a Spin Qubit Array](https://arxiv.org/abs/2507.11918) (2025) - Electron spin, T2: 6e-05s on Semiconductor spins, Five-qubit array, averages over the qubits: T2 = Hahn echo decay time ~60 µs, T2* ~10.3 µs; pi/2 gate fidelities above 99.99%; not reported: T1


## Quick Start

```bash
git clone https://github.com/francois-marie/awesome-quantum-computing-experiments.git
cd awesome-quantum-computing-experiments
pip install -e ".[test]"
make all        # regenerate plots (out/) and this README
make test       # run the test suite
```

Individual targets: `make plots`, `make readme`, `make export_pdf`. Each plot can also be produced on its own, for example `python -m src.plotting.entangled_error_plot`.

## Local Development

The website is an [Astro](https://astro.build) site in [`site/`](site/). It reads the CSV files in `data/` and the figure JSON in `out/figures/` at build time, so run `make plots` first if the figures are missing.

```bash
cd site
npm install
npm run dev     # http://localhost:4321/awesome-quantum-computing-experiments/
npm run build   # static output in site/dist
```

## Contributing

Contributions are welcome. Add a row to the relevant CSV in `data/` and open a pull request, or open an issue with the paper link. See the [Contributing Guide](docs/CONTRIBUTING.md).

## Citation

If you use this dataset in your research, please cite:

```bibtex
@unpublished{leregentAwesomeQuantumComputing2025,
  title = {Awesome Quantum Computing Experiments: Benchmarking Experimental Progress Towards Fault-Tolerant Quantum Computation},
  author = {Le Régent, François-Marie},
  date = {2025-07-04},
  doi = {10.48550/arXiv.2507.03678},
  url = {http://arxiv.org/abs/2507.03678},
}
```

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
