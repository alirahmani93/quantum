# Learning Plan — long-term, 2–3 hrs/week

Built on the 6-phase roadmap in `README.md`, re-paced for a sustainable
**2–3 hours per week**. Total realistic timeline: **~7 months** of steady work.

This is a marathon, not a sprint. The biggest risk is drift, not pace.
- Each *session* = ~2 hrs: read a little, run a lesson, tweak it, write 1
  paragraph in `notes/`. That's it.
- **Exit checks**, not dates, are the gate. If you take 3 weeks on one lesson
  because life happened, you took 3 weeks. Don't skip.
- One sitting per week is fine. Two is great. Zero for a week is okay too —
  but re-read `notes/why.md` before you start the next one.

---

## Phase 0 — Setup & mental model (~2 weeks)

**Goal:** Aer simulator running, you can describe a qubit *without* saying
"0 and 1 at the same time."

- **Session 1 (2 hrs):** Install deps, run `lessons/01_hello_qubit.py`, read
  the comments slowly, look at the Bell histogram. Write `notes/01_qubits.md`
  in your own words.
- **Session 2 (2 hrs):** Tweak the lesson — replace `H` with `RY(θ)` for
  `θ ∈ [0, π/4, π/2, 3π/4, π]`. Watch how the histogram shifts. Append to
  `notes/01_qubits.md`: "amplitudes aren't probabilities — they're complex
  numbers whose **squared magnitude** gives probability."

**Exit check:** explain the Bell-state output to a non-quantum engineer in 60
seconds, without saying "both 0 and 1 at the same time."

---

## Phase 1 — Single qubit (~1 month, 4 sessions)

**Goal:** Fluent with the universal single-qubit gate set.

- **Session 1:** `lessons/02_gates_X_H_Z.py` — Pauli gates + Hadamard. What each does to `|0>` and `|+>`.
- **Session 2:** `lessons/03_rotations_RX_RY_RZ.py` — parametrized rotations.
- **Session 3:** `lessons/04_bloch_sphere.py` — `plot_bloch_multivector`. Visualize all the gates from sessions 1–2 as Bloch-sphere rotations.
- **Session 4:** Build it yourself — circuit preparing `|+>`, `|->`, `|i>`, `|-i>`; measure each in the right basis to verify. No copy-paste.

**Exit check:** given any 1-qubit unitary as a matrix, you can describe what it
does geometrically (which axis, what angle).

---

## Phase 2 — Multi-qubit & entanglement (~3 weeks)

**Goal:** You feel the difference between a *product state* and an *entangled state*.

- **Session 1:** `lessons/05_tensor_products.py` — 2-qubit state space is 4-D, not 2+2.
- **Session 2:** `lessons/06_bell_states.py` — all 4 Bell states + reduced density matrices.
- **Session 3:** `lessons/07_ghz_state.py` — 3-qubit GHZ + scale to 5.

**Exit check:** write a paragraph: why is entanglement the *resource* quantum
algorithms spend? Use a software analogy (shared seeds vs. truly correlated
outputs).

---

## Phase 3 — First real algorithms (~2 months)

**Goal:** You've felt a quantum speedup with your own hands.

### Deutsch–Jozsa (~3 weeks)
- **Session 1:** Read the problem statement. Why is "1 query vs. many" the demo?
- **Session 2:** Implement on 2 qubits with a constant oracle.
- **Session 3:** Vary the oracle (balanced vs. constant), confirm one-shot decides.

### Grover's search (~5 weeks)
- **Session 1:** Build intuition for *amplitude amplification* — the mechanism, not the algorithm.
- **Session 2:** Implement a 3-qubit Grover marking one solution.
- **Session 3:** Scale to 4 qubits; mark two solutions.
- **Session 4:** Plot success probability vs. iteration count. Find the sweet spot. Notice over-iterating *hurts*.
- **Session 5:** Write the exit-check paragraph.

**Exit check:** explain *why* Grover is √N and not faster (lower-bound intuition,
in your own words).

---

## Phase 4 — Hybrid quantum-classical (~2.5 months)

**This is where the bridge-building skill lives. Go slow here.**

### VQE — Variational Quantum Eigensolver (~4 weeks)
- **Session 1:** Read the pattern: classical optimizer + parametrized circuit + cost function. Sketch the loop on paper.
- **Session 2:** Build the ansatz with `RealAmplitudes`. Inspect the circuit.
- **Session 3:** Wire up COBYLA as the classical optimizer. Watch it converge on a toy 1-qubit Hamiltonian.
- **Session 4:** Scale to H₂ ground-state energy at fixed bond length.

> Engineering framing to keep in mind: this is a **classical service driving a
> quantum backend in a loop**. That's the API shape you'll productionize in Phase 5.

### QAOA — Quantum Approximate Optimization (~3 weeks)
- **Session 1:** Frame Max-Cut as a combinatorial problem. Solve it classically by brute force on 5 nodes.
- **Session 2:** Implement p=1 QAOA. Compare to brute force.
- **Session 3:** Try p=2. Measure the gap to classical. **Be honest about it** — at p=1 you usually lose. That gap is part of the skill.

### QML — Quantum ML intuition via PennyLane (~3 weeks)
- **Session 1:** `pip install pennylane`. Read 1 demo. Understand that quantum layers are differentiable modules.
- **Session 2:** Build a tiny variational classifier on a 2D toy dataset.
- **Session 3:** Compare to a 1-layer classical NN. **Be honest** about which won and why.

---

## Phase 5 — Engineering the bridge (~6 weeks)

**Your real target. The whole plan converges here.**

### Real hardware & noise (~2 weeks)
- **Session 1:** Create an IBM Quantum account. Submit a tiny Bell-state job. Feel the queue.
- **Session 2:** Run Phase 4's VQE on simulator vs. real hardware. Quantify the gap. Read about T1/T2, depolarizing noise, readout error.

### Capstone bridge service (~4 weeks)
A FastAPI service that exposes QAOA as an HTTP endpoint with a classical fallback.

- **Session 1:** Scaffold the FastAPI service. `POST /optimize` accepts a Max-Cut graph as JSON; `GET /optimize/{id}` returns the result.
- **Session 2:** Wire the classical fallback (brute force or a heuristic). Make sure the API works end-to-end with `?engine=classical`.
- **Session 3:** Wire the quantum path using Qiskit Runtime async jobs. `?engine=quantum`.
- **Session 4:** Add wall-clock + cost logging per request. Write a short `notes/capstone_lessons.md` — what was easy, what was hard, when would you actually recommend the quantum path.

**This is the artifact.** It's how 99% of real near-term quantum will get used:
classical apps calling quantum as a remote accelerator for narrow subproblems.

---

## Cross-cutting habits (these matter more than the curriculum)

1. **`notes/<topic>.md` per lesson, in your own words.** That file is the real
   proof you learned it. If you can't write the note, you didn't learn it.
2. **One honest sentence per lesson:** *"Would this beat a classical solver
   today? Why?"* Builds judgment for hype vs. real.
3. **Verify SDK calls with Context7** before each lesson. Qiskit 1.x → 2.x
   changed primitives, providers, and `qiskit-ibm-runtime`.
4. **Re-read `notes/why.md`** any week you feel like quitting.
5. **Resources:** Qiskit textbook (now "IBM Quantum Learning"), Nielsen & Chuang
   Ch. 1–4 as a math *reference* (skim, don't grind), PennyLane demos.

---

## Estimated timeline at 2–3 hrs/week

| Phase | Duration | Sessions |
|-------|----------|----------|
| 0 — Setup | 2 weeks | 2 |
| 1 — Single qubit | 4 weeks | 4 |
| 2 — Multi-qubit | 3 weeks | 3 |
| 3 — Algorithms | 8 weeks | 8 |
| 4 — Hybrid | 10 weeks | 10 |
| 5 — Bridge | 6 weeks | 6 |
| **Total** | **~33 weeks (~7 months)** | **~33 sessions** |

Real life will stretch this. Plan for ~9 months.

---

## What you can claim at the end

> "I can build hybrid classical-quantum services using current SDKs, evaluate
> whether a problem actually benefits from quantum, and explain the gap between
> today's noisy hardware and the ambitious headlines."

That's the 90th-percentile profile — exactly the bridge-builder role flagged in
the root `~/work/README.md`.

---

## Progress tracker

Tick by exit check, not by date.

- [ ] Phase 0 — Setup & mental model
- [ ] Phase 1 — Single qubit
- [ ] Phase 2 — Multi-qubit & entanglement
- [ ] Phase 3 — Deutsch–Jozsa, Grover
- [ ] Phase 4 — VQE, QAOA, QML
- [ ] Phase 5 — Real hardware + capstone bridge service
