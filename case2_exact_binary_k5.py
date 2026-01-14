"""
Case 2: Exact Binary Phase (k = 5)
Input: eigenstate = |4>, n = 4, theta = 5/16
Expected Output: Bitstring '1010' (little-endian) = 0101 (big-endian)
Estimated theta = 0.3125 (Exact)
"""

import numpy as np
from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
from iqft_core import qft, iqft


def case2_exact_binary_k5():
    """
    Test IQFT with exact binary phase theta = 5/16.
    Phase can be exactly represented with 4 qubits.
    """
    print("=" * 60)
    print("CASE 2: EXACT BINARY PHASE (k = 5)")
    print("=" * 60)

    n = 4  # Number of qubits
    eigenstate = 4  # |4>
    theta = 5 / 16  # Phase value

    print(f"Parameters:")
    print(f"  n = {n} qubits")
    print(f"  eigenstate = |{eigenstate}>")
    print(f"  theta = {theta} = 5/16")
    print(f"  Binary representation: {format(int(theta * 2**n), f'0{n}b')}")
    print()

    # Create quantum circuit
    qc = QuantumCircuit(n, n)

    # Initialize eigenstate |4> = |0100> in big-endian
    # In little-endian (Qiskit): qubit 0 is LSB, so |4> = |0010>
    qc.x(2)  # Set qubit 2 (which is bit position 2 from right in little-endian)

    # Apply QFT to encode the phase
    qft(qc, n)

    # Apply phase encoding: theta = 5/16 = 0.0101 in binary
    # k = 5, so we need to rotate qubits 0 and 2
    k = int(theta * (2 ** n))  # k = 5
    for i in range(n):
        if (k >> i) & 1:
            qc.p(np.pi, i)

    # Apply IQFT to decode the phase
    iqft(qc, n)

    # Measure all qubits
    qc.measure(range(n), range(n))

    print("Circuit created with QFT -> Phase Encoding -> IQFT")
    print()

    # Simulate the circuit
    simulator = AerSimulator()
    compiled_circuit = transpile(qc, simulator)
    job = simulator.run(compiled_circuit, shots=1024)
    result = job.result()
    counts = result.get_counts()

    print("Measurement Results:")
    print(f"  Counts: {counts}")
    print()

    # Get the most frequent bitstring
    most_frequent = max(counts, key=counts.get)
    print(f"Most frequent bitstring: '{most_frequent}' (little-endian)")

    # Convert to big-endian and estimate theta
    big_endian = most_frequent[::-1]
    estimated_value = int(big_endian, 2)
    estimated_theta = estimated_value / (2 ** n)

    print(f"Big-endian representation: '{big_endian}'")
    print(f"Decimal value: {estimated_value}")
    print(f"Estimated theta = {estimated_theta}")
    print()

    # Verify result
    expected_bitstring = '1010'  # Little-endian for 0101 big-endian
    if most_frequent == expected_bitstring:
        print("[SUCCESS] RESULT: EXACT MATCH!")
        print(f"  Expected: '{expected_bitstring}' -> theta = {theta}")
        print(f"  Measured: '{most_frequent}' -> theta = {estimated_theta}")
    else:
        print(f"[FAIL] Result differs from expected '{expected_bitstring}'")

    print("=" * 60)
    print()

    return counts, estimated_theta


if __name__ == "__main__":
    case2_exact_binary_k5()
