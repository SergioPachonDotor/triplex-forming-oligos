# Triplex-Forming Oligonucleotide (TFO) Designer

A research project for the computational design of **triplex-forming oligonucleotides (TFOs)**, combining canonical rule-based design, thermodynamic modeling of DNA triplex stability, and a **decoder-only transformer (GPT-style) implemented from scratch in PyTorch** that learns to generate valid TFO sequences.

TFOs are short single strands that bind to the major groove of a polypurine–polypyrimidine DNA duplex through Hoogsteen hydrogen bonds, forming a **parallel pyrimidine-motif triple helix**. Designing sequences that reliably form stable triplexes is a non-trivial combinatorial and biophysical problem — this project approaches it from three complementary angles.

> **Status:** research prototype developed as part of doctoral thesis work in bioinformatics/engineering. Trained model weights, datasets, and generated results are **intentionally not included** in this repository.

---

## Approach

The project is organized around three objectives:

### 1. Rule-based design & synthetic data generation (`Objective_1/`)
A classical, interpretable baseline that designs and filters candidate oligonucleotides according to the **canonical rules for TFO formation**, and generates synthetic training data:

- `GeneModel`, `FastaProcessor` — load a gene from FASTA, compute the complementary strand and k-mers.
- `OligoStats` — filters that enforce canonical TFO rules: guanine content (40–90%), pyrimidine stops, guanine/adenine repetition constraints, and pyrimidine start.
- `PredictorTFO` — maps base triplets to their Hoogsteen / reverse-Hoogsteen binding type (context window of 11 bp, ≈ one turn of the double helix).
- `OligoSimulator`, `TFODesigner`, `SyntheticDataGenerator` — simulate candidate oligos and assemble labeled synthetic datasets.

### 2. Thermodynamic model (`ModelTFO/`)
A biophysical model of **parallel DNA triplex formation** under acidic conditions, written up in LaTeX (`model/model.tex`, compiled `model.pdf`). It extends nearest-neighbor duplex models with additional experimental parameters, explicitly accounting for cytosine protonation (C⁺), Hoogsteen contributions, and the pH dependence of the free energy of triplex formation (ΔG°). Accompanying notebooks explore the model numerically.

### 3. Generative transformer (`Objective_2/`)
A **decoder-only transformer built from scratch** (no high-level model libraries) that learns the "grammar" of valid triplexes and generates TFO strands autoregressively.

Triplex structures are serialized into a compact token alphabet (`A T G C - .`) that encodes the target duplex (both strands) and the third strand together, so the model learns the mapping from a target site to a valid third strand. Generated candidates are then scored against the canonical-rule filters in `tools/metrics.py`.

**Architecture (implemented from first principles):**
- Token + positional embeddings
- Causal (masked) **scaled dot-product self-attention** — `head.py`
- **Multi-head attention** with output projection — `multiheadattention.py`
- Pre-norm **transformer blocks**: `x = x + MHA(LN(x))`, then `x = x + FFN(LN(x))` — `block.py`
- Position-wise **feed-forward** network (`Linear → ReLU → Linear`, 4× expansion) — `neuralnetwork.py`
- Final LayerNorm + linear language-model head, cross-entropy training, and autoregressive `generate()` with multinomial sampling — `tfodesigner.py`

**Default hyperparameters** (`hyperparameters.py`): `n_embd=128`, `n_head=32`, `n_layer=16`, `block_size=64`, `batch_size=64`, `learning_rate=1e-3`, `max_iters=5000`.

---

## Repository structure

```
.
├── Objective_1/            # Rule-based design + synthetic data generation
│   ├── GeneModel.py
│   ├── FastaProcessor.py
│   ├── OligoStats.py
│   ├── PredictorTFO.py
│   ├── OligoSimulator.py
│   ├── TFODesigner.py
│   ├── SyntheticDataGenerator.py
│   └── test.ipynb
├── ModelTFO/               # Thermodynamic model of triplex formation
│   ├── model/model.tex     # LaTeX write-up (+ compiled model.pdf)
│   ├── model.ipynb
│   └── model_2.ipynb
├── Objective_2/            # From-scratch GPT-style transformer
│   ├── head.py
│   ├── multiheadattention.py
│   ├── block.py
│   ├── neuralnetwork.py
│   ├── tfodesigner.py
│   ├── datatools.py
│   ├── hyperparameters.py
│   ├── dataprettier.py
│   └── tools/              # sequence coding, metrics, file & sequence utils
├── requirements.txt
└── README.md
```

---

## Installation

Requires Python 3.10+ (the code uses modern type-hint syntax).

```bash
git clone https://github.com/SergioPachonDotor/<repo-name>.git
cd <repo-name>
python -m venv .venv && source .venv/bin/activate   # optional
pip install -r requirements.txt
```

Training the transformer on a GPU is recommended (the modules default to `device='cuda'`; switch to `'cpu'` if no GPU is available).

## Usage

Each objective is self-contained. The notebooks (`test.ipynb`, `stats_analysis.ipynb`, `model.ipynb`) show end-to-end examples for data generation, model exploration, and training/generation. High-level sketch for the generative model:

```python
from tfodesigner import TFODesigner
# 1) encode triplex sequences into token ids (see tools/sequencecoding.py & datatools.py)
# 2) instantiate the model with the hyperparameters in hyperparameters.py
# 3) train with the loop utilities in datatools.py (choose_batch / estimate_loss)
# 4) sample new candidate TFOs with model.generate(...)
# 5) score candidates with tools/metrics.py (canonical TFO filters)
```

## Data & results

Datasets, trained weights, and generated sequences are **deliberately excluded** from this repository. The code here documents the methodology and architecture; results are part of ongoing / unpublished research.

## License

Released under the MIT License — see [`LICENSE`](LICENSE). Note that this work is associated with academic thesis research; please confirm attribution and any institutional rights before reuse.

## Author

**Sergio Andrés Pachón Dotor** — [github.com/SergioPachonDotor](https://github.com/SergioPachonDotor) · [linkedin.com/in/sergio-pachon-d](https://www.linkedin.com/in/sergio-pachon-d)

If you use or build on this work, a citation or link back is appreciated.
