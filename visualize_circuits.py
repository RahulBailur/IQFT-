"""
Circuit Visualization Script

This script generates visual representations of the QFT and IQFT circuits
for educational purposes.
"""

from qiskit import QuantumCircuit
from iqft_core import qft, iqft


def visualize_qft(n=3):
    """
    Create and display QFT circuit.

    Args:
        n: Number of qubits (default: 3)
    """
    print(f"Quantum Fourier Transform (QFT) - {n} qubits")
    print("=" * 60)

    qc = QuantumCircuit(n)
    qft(qc, n)

    print(qc.draw(output='text', fold=-1))
    print()

    return qc


def visualize_iqft(n=3):
    """
    Create and display IQFT circuit.

    Args:
        n: Number of qubits (default: 3)
    """
    print(f"Inverse Quantum Fourier Transform (IQFT) - {n} qubits")
    print("=" * 60)

    qc = QuantumCircuit(n)
    iqft(qc, n)

    print(qc.draw(output='text', fold=-1))
    print()

    return qc


def visualize_case1_circuit():
    """Visualize complete circuit for Case 1."""
    import numpy as np

    print("Case 1: Complete Circuit (Eigenstate preparation → QFT → Phase → IQFT)")
    print("=" * 80)

    n = 3
    theta = 1 / 8

    qc = QuantumCircuit(n, n)

    # Label sections
    qc.barrier(label='Init |1⟩')
    qc.x(0)

    qc.barrier(label='QFT')
    qft(qc, n)

    qc.barrier(label='Phase θ=1/8')
    k = int(theta * (2 ** n))
    for i in range(n):
        if (k >> i) & 1:
            qc.p(np.pi, i)

    qc.barrier(label='IQFT')
    iqft(qc, n)

    qc.barrier(label='Measure')
    qc.measure(range(n), range(n))

    print(qc.draw(output='text', fold=-1))
    print()

    return qc


def show_gate_counts(circuit):
    """Display gate count statistics for a circuit."""
    from collections import Counter

    gates = [instruction.operation.name for instruction in circuit.data]
    gate_counts = Counter(gates)

    print("Gate Statistics:")
    print("-" * 40)
    for gate, count in sorted(gate_counts.items()):
        print(f"  {gate:15s}: {count:3d}")
    print(f"  {'Total':15s}: {len(gates):3d}")
    print()


def compare_qft_iqft(n=3):
    """Compare QFT and IQFT circuits side by side."""
    print("\n" + "=" * 80)
    print("COMPARISON: QFT vs IQFT")
    print("=" * 80 + "\n")

    qft_circuit = visualize_qft(n)
    print()

    iqft_circuit = visualize_iqft(n)
    print()

    print("QFT Gate Statistics:")
    show_gate_counts(qft_circuit)

    print("IQFT Gate Statistics:")
    show_gate_counts(iqft_circuit)


def main():
    """Main visualization routine."""
    print("\n")
    print("╔" + "=" * 78 + "╗")
    print("║" + " IQFT CIRCUIT VISUALIZATION ".center(78) + "║")
    print("╚" + "=" * 78 + "╝")
    print("\n")

    # Show QFT and IQFT for 3 qubits
    compare_qft_iqft(n=3)

    print("\n" + "=" * 80)
    print()

    # Show complete Case 1 circuit
    case1_circuit = visualize_case1_circuit()
    show_gate_counts(case1_circuit)

    print("=" * 80)
    print("\nVisualization complete!")
    print("\nNote: For graphical circuit diagrams, you can use:")
    print("  circuit.draw('mpl')  # Requires matplotlib")
    print("  circuit.draw('latex')  # Requires LaTeX")
    print("=" * 80)
    print()


if __name__ == "__main__":
    main()
