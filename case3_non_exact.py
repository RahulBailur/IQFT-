"""
Case 3: Non-Exact Phase
Input: eigenstate = |1>, n = 3, theta = 0.3
Expected Output: Most frequent bitstring '010' (little-endian) = 010 (big-endian)
Estimated theta ~ 0.25 (Approximate, since 0.3 cannot be exactly represented)
"""

import numpy as np
from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
from iqft_core import qft, iqft


def case3_non_exact():
    """
    Test IQFT with non-exact binary phase theta = 0.3.
    Phase cannot be exactly represented with 3 qubits.
    Expected to get best approximation: 0.25 = 2/8 = 0.010 in binary.
    """
    print("=" * 60)
    print("CASE 3: NON-EXACT PHASE")
    print("=" * 60)

    n = 3  # Number of qubits
    eigenstate = 1  # |1>
    theta = 0.3  # Phase value (cannot be exactly represented)

    print(f"Parameters:")
    print(f"  n = {n} qubits")
    print(f"  eigenstate = |{eigenstate}>")
    print(f"  theta = {theta}")
    print(f"  Note: theta = 0.3 cannot be exactly represented with {n} qubits")
    print(f"  Closest representable values:")
    for k in range(2**n):
        approx = k / (2**n)
        print(f"    {k}/{2**n} = {approx:.4f} (binary: {format(k, f'0{n}b')})")
    print()

    # Create quantum circuit
    qc = QuantumCircuit(n, n)

    # Initialize eigenstate |1>
    qc.x(0)  # Qiskit uses little-endian

    # Apply QFT to prepare for phase encoding
    qft(qc, n)

    # Apply phase rotation for theta = 0.3
    # Since we can't represent 0.3 exactly, we apply the actual phase
    # and let IQFT approximate it to the nearest representable value
    phase_angle = 2 * np.pi * theta
    for i in range(n):
        qc.p(phase_angle / (2 ** (n - 1 - i)), i)

    # Apply IQFT to decode the phase
    iqft(qc, n)

    # Measure all qubits
    qc.measure(range(n), range(n))

    print("Circuit created with QFT -> Phase Encoding -> IQFT")
    print()

    # Simulate the circuit
    simulator = AerSimulator()
    compiled_circuit = transpile(qc, simulator)
    job = simulator.run(compiled_circuit, shots=2048)  # More shots for non-exact case
    result = job.result()
    counts = result.get_counts()

    print("Measurement Results:")
    for bitstring in sorted(counts.keys(), key=lambda x: counts[x], reverse=True):
        big_endian = bitstring[::-1]
        value = int(big_endian, 2)
        theta_approx = value / (2 ** n)
        print(f"  '{bitstring}' (LE) = '{big_endian}' (BE): {counts[bitstring]:4d} shots -> theta ~ {theta_approx:.4f}")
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
    print(f"Actual theta = {theta}")
    print(f"Error: {abs(estimated_theta - theta):.4f}")
    print()

    # Verify result
    expected_bitstring = '010'  # Little-endian for 010 big-endian (theta = 0.25)
    if most_frequent == expected_bitstring:
        print("[SUCCESS] RESULT: MATCHES EXPECTED APPROXIMATION!")
        print(f"  Expected closest: '{expected_bitstring}' -> theta = 0.25")
        print(f"  Measured: '{most_frequent}' -> theta = {estimated_theta}")
        print(f"  This is the closest representable value to theta = {theta}")
    else:
        print(f"Most frequent result: '{most_frequent}' -> theta = {estimated_theta}")
        print(f"Expected approximation: '{expected_bitstring}' -> theta = 0.25")

    print("=" * 60)
    print()

    return counts, estimated_theta


if __name__ == "__main__":
    case3_non_exact()
