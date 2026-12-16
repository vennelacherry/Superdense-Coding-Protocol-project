"""
Project 7: Superdense Coding Protocol
Demonstrates transmission of two classical bits by sending one qubit,
provided Alice and Bob share a pre-established Bell pair.

Install:
    python -m pip install "qiskit[visualization]>=1.0" qiskit-aer matplotlib

Run:
    python superdense_coding.py
"""
from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
from qiskit.visualization import plot_histogram
import matplotlib.pyplot as plt

SHOTS = 1024

# Mapping follows the project handbook:
# 00 -> I, 01 -> X, 10 -> Z, 11 -> ZX (implemented as Z then X).
ENCODING_GATES = {
    "00": "I",
    "01": "X",
    "10": "Z",
    "11": "ZX",
}

def build_protocol(message: str) -> QuantumCircuit:
    """Build Bell-pair preparation, Alice encoding, Bob decoding and measurement."""
    if message not in ENCODING_GATES:
        raise ValueError("Message must be one of: 00, 01, 10, 11")

    qc = QuantumCircuit(2, 2, name=f"SDC_{message}")

    # 1. Prepare a shared Bell pair |Phi+> = (|00> + |11>) / sqrt(2).
    # q0 belongs to Alice; q1 belongs to Bob.
    qc.h(0)
    qc.cx(0, 1)
    qc.barrier()

    # 2. Alice encodes her two-bit message using operations on q0 only.
    if message == "01":
        qc.x(0)
    elif message == "10":
        qc.z(0)
    elif message == "11":
        # Applying Z then X is equivalent to ZX up to an unobservable global phase.
        qc.z(0)
        qc.x(0)
    qc.barrier()

    # 3. Bob decodes by reversing Bell-pair preparation.
    qc.cx(0, 1)
    qc.h(0)
    qc.barrier()

    # Qiskit displays classical bits as c1c0. Map q0 -> c1 and q1 -> c0
    # so the displayed bitstring matches the handbook's 00/01/10/11 mapping.
    qc.measure(0, 1)
    qc.measure(1, 0)
    return qc


def run_all_messages(shots: int = SHOTS):
    simulator = AerSimulator()
    results = {}

    print("\\nSUPERDENSE CODING - IDEAL SIMULATOR RESULTS")
    print("=" * 55)

    for message in ("00", "01", "10", "11"):
        circuit = build_protocol(message)
        compiled = transpile(circuit, simulator)
        result = simulator.run(compiled, shots=shots, seed_simulator=42).result()
        counts = result.get_counts(compiled)
        results[message] = counts

        # In an ideal simulator, every shot should decode to the sent message.
        decoded = max(counts, key=counts.get)
        success = counts.get(message, 0) / shots * 100
        print(f"Sent: {message} | Gates: {ENCODING_GATES[message]:<2} "
              f"| Counts: {counts} | Decoded: {decoded} | Success: {success:.2f}%")
        assert decoded == message, f"Decoding failed for {message}"

        # Save a circuit diagram for evidence.
        try:
            fig = circuit.draw(output="mpl")
            fig.savefig(f"circuit_{message}.png", dpi=180, bbox_inches="tight")
            plt.close(fig)
        except Exception as exc:
            print(f"Could not save circuit_{message}.png: {exc}")

    # Save a histogram for each input message.
    for message, counts in results.items():
        fig = plot_histogram(counts, title=f"Decoded result for message {message}")
        fig.savefig(f"histogram_{message}.png", dpi=180, bbox_inches="tight")
        plt.close(fig)

    print("\\nValidation passed: all four messages decoded correctly.")
    print("Circuit and histogram PNG files have been saved in the current folder.")
    return results


if __name__ == "__main__":
    run_all_messages()
