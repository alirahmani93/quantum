"""
Lesson 01 — Hello, qubit (superposition + entanglement)

Run:  python lessons/01_hello_qubit.py

The engineer's mental model
---------------------------
A classical bit is 0 or 1. A qubit, before you measure it, is a *vector of amplitudes*
over the states |0> and |1>. You can't read those amplitudes directly — you can only
"measure", which randomly collapses the qubit to 0 or 1 with probabilities set by the
amplitudes. So you run the circuit thousands of times ("shots") and look at the histogram
of outcomes — like only being allowed one `.sample()` per run from a distribution you
never see directly.

This lesson builds a 2-qubit "Bell state": the textbook hello-world that shows the two
things that make quantum different from classical:
  1. superposition  — one qubit in both 0 and 1 at once (the Hadamard gate, H)
  2. entanglement   — two qubits whose results are perfectly correlated (the CNOT gate)

Expected result: roughly 50% "00" and 50% "11", and almost never "01" or "10".
The two qubits always agree — even though each one alone looks random. No classical pair
of coins can do that. That correlation is the raw resource quantum algorithms exploit.
"""

from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator


def build_bell_circuit() -> QuantumCircuit:
    # 2 qubits, 2 classical bits to record their measurements.
    qc = QuantumCircuit(2, 2)

    # H on qubit 0: put it into an equal superposition of |0> and |1>.
    qc.h(0)

    # CNOT (cx): flip qubit 1 *if* qubit 0 is 1. This entangles them — now the pair is
    # in "both 00 and 11 at once", not two independent qubits.
    qc.cx(0, 1)

    # Measure both qubits into the classical bits.
    qc.measure([0, 1], [0, 1])
    return qc


def main() -> None:
    qc = build_bell_circuit()

    # An ASCII drawing of the circuit — handy for building intuition.
    print("Circuit:")
    print(qc.draw(output="text"))

    # AerSimulator runs the circuit locally — no quantum hardware or account needed.
    sim = AerSimulator()
    compiled = transpile(qc, sim)          # adapt the circuit to the backend's gates
    result = sim.run(compiled, shots=1024).result()
    counts = result.get_counts()

    print("\nMeasurement counts over 1024 shots:")
    for outcome in sorted(counts):
        n = counts[outcome]
        bar = "#" * (n * 40 // 1024)
        print(f"  {outcome}: {n:4d}  {bar}")

    print(
        "\nNotice: almost all outcomes are 00 or 11 — the qubits are entangled and always\n"
        "agree. Each qubit alone is ~50/50 random, yet their results are locked together.\n"
        "That non-classical correlation is what later algorithms (Grover, VQE, QAOA) build on."
    )


if __name__ == "__main__":
    main()
