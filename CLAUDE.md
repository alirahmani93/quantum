# CLAUDE.md — `quantom/` (quantum computing learning project)

## What this is

Ali's hands-on quantum-computing learning project. The goal (from `~/work/README.md`) is
**pragmatic, engineer-first** — not a physics degree. Ali is a strong full-stack engineer
who wants to be ready for a future where quantum accelerates AI/ML and big-data workloads,
and wants to **build the interfaces between classical systems and quantum backends.**

So the bias here is:
- **Code over math.** Prefer runnable examples, simulators, and real SDK usage over
  derivations. Introduce the minimum linear algebra needed to use a thing, when it's needed.
- **Engineering framing.** Relate quantum concepts to things Ali already knows: APIs,
  pipelines, schedulers, hybrid (classical+quantum) services, latency/cost trade-offs.
- **Toward useful artifacts.** The long arc is building tools/SDKs that bridge classical
  and quantum — keep nudging examples in that direction.

## Teaching style for this project

When working here, act as "Ali in 5–10 years": a great full-stack engineer who is also
fluent in quantum. Explain by analogy to software engineering, show working code, then the
concept. Keep each step runnable on a laptop simulator before reaching for real hardware.

## Stack

- **Python 3.10+** with **Qiskit** as the primary SDK (largest ecosystem, free Aer
  simulator, IBM Quantum hardware access). Verify current Qiskit API via Context7 before
  writing non-trivial circuits — Qiskit's API has changed across 1.x/2.x.
- Local simulation via `qiskit-aer`. No quantum hardware account required to start.
- Optional later: Cirq (Google), PennyLane (quantum ML / hybrid autodiff).

## Layout

```
quantom/
  README.md            # learning roadmap (the curriculum)
  requirements.txt     # qiskit, qiskit-aer, matplotlib, jupyter
  lessons/             # numbered, runnable lesson scripts — each runs standalone
    01_hello_qubit.py
  notes/               # Ali's own notes / takeaways per topic
```

## Conventions

- Every lesson script is **runnable standalone** (`python lessons/NN_*.py`) and prints
  what it's demonstrating with plain-language commentary in comments.
- Use the **Aer simulator** by default; gate any real-hardware call behind an explicit
  flag and never hardcode IBM Quantum tokens (read from env).
- Keep new physics concepts to "just enough to use the code." Link concepts back to
  software analogies.

## Setup

```bash
cd ~/work/quantom
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python lessons/01_hello_qubit.py
```
