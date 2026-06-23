# quantom — pragmatic quantum computing for engineers

A hands-on path to working quantum-computing fluency, built for a full-stack engineer who
wants to **build the bridges between classical and quantum systems** — not to become a
physicist. Code first, math only as needed.

## The roadmap

Each phase ends with something runnable. Don't move on until the code makes sense.

### Phase 0 — Setup & intuition
- Install Qiskit + Aer, run your first circuit on a local simulator.
- Mental model: a qubit is not "0 or 1" — it's a vector of *amplitudes* you can only
  sample from. Measurement collapses it. (Analogy: a probability distribution you can
  only `.sample()` once per shot.)
- ▶ `lessons/01_hello_qubit.py`

### Phase 1 — The single qubit
- Superposition (Hadamard), the Bloch sphere, basic gates (X, H, Z, RX/RY/RZ).
- "Shots" = repeated runs to estimate the distribution. Why you always run thousands.

### Phase 2 — Multiple qubits & entanglement
- Tensor products, the Bell state, why entanglement is the real source of quantum power.
- CNOT and building correlations no classical bits can have.

### Phase 3 — Your first real algorithms
- Deutsch–Jozsa & Grover's search: *why* quantum can beat classical for specific problems.
- Framing: these are the "for-loops" of quantum — learn the shape, not just the result.

### Phase 4 — The hybrid frontier (the part that matters for Ali's goal)
- **Variational circuits** (VQE / QAOA): classical optimizer drives a quantum circuit in a
  loop. This is the practical near-term pattern — a *classical service orchestrating a
  quantum backend*, which is exactly the bridge work.
- Quantum machine learning intuition via PennyLane (quantum layers + classical autodiff).

### Phase 5 — Engineering the bridge
- Talking to real backends (IBM Quantum), queueing, noise, and why error matters.
- Designing a clean API boundary: classical app → job submission → result handling.
- Cost/latency reality: when quantum is worth it and when a simulator or classical
  solver wins. (Honesty about today's limits is part of the skill.)

## Run it

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python lessons/01_hello_qubit.py
```

## A note on honesty

Quantum hardware in this era is noisy and small. Most "quantum advantage" claims are
narrow or aspirational. This project optimizes for *real* understanding and *real* hybrid
engineering skill — not hype. When something only works in theory, we'll say so.
