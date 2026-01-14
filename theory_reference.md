# IQFT Theory Reference

## Quick Reference Guide for Inverse Quantum Fourier Transform

---

## Key Formulas

### Quantum Fourier Transform (QFT)

Transform a computational basis state |j⟩:

```
QFT|j⟩ = (1/√2^n) Σ(k=0 to 2^n-1) e^(2πijk/2^n) |k⟩
```

Alternative product representation:

```
QFT|j⟩ = (1/2^(n/2)) ⊗(k=1 to n) [|0⟩ + e^(2πij/2^k)|1⟩]
```

### Inverse Quantum Fourier Transform (IQFT)

Reverses the QFT:

```
IQFT|k⟩ = (1/√2^n) Σ(j=0 to 2^n-1) e^(-2πijk/2^n) |j⟩
```

Product form:

```
IQFT = QFT†  (adjoint/conjugate transpose of QFT)
```

---

## Phase Encoding

### Binary Phase Representation

A phase θ in range [0, 1) can be represented in binary as:

```
θ = 0.θ₁θ₂θ₃...θₙ = Σ(i=1 to n) θᵢ/2^i
```

Example:
- θ = 1/8 = 0.001₂ (exact with 3 bits)
- θ = 5/16 = 0.0101₂ (exact with 4 bits)
- θ = 0.3 ≈ 0.010₂ ≈ 0.25 (approximate with 3 bits)

### Exactness Condition

A phase θ can be **exactly** represented with n qubits if and only if:

```
θ = k/2^n  where k is an integer, 0 ≤ k < 2^n
```

---

## Circuit Implementation

### QFT Circuit Structure

For n qubits (indexed 0 to n-1):

```
For each qubit i from 0 to n-1:
  1. Apply H(i)
  2. For each qubit j from i+1 to n-1:
     Apply CP(2π/2^(j-i+1), control=j, target=i)

Swap qubits to reverse order
```

### IQFT Circuit Structure

Reverse of QFT with negated phase angles:

```
Swap qubits to reverse order

For each qubit i from n-1 down to 0:
  1. For each qubit j from n-1 down to i+1:
     Apply CP(-2π/2^(j-i+1), control=j, target=i)
  2. Apply H(i)
```

---

## Gate Definitions

### Hadamard Gate (H)

```
H = (1/√2) [1   1 ]
           [1  -1 ]
```

Creates equal superposition: H|0⟩ = (|0⟩ + |1⟩)/√2

### Controlled Phase Gate (CP)

```
CP(θ) = [1  0  0      0    ]
        [0  1  0      0    ]
        [0  0  1      0    ]
        [0  0  0  e^(iθ)  ]
```

Applies phase e^(iθ) to |11⟩ state.

For IQFT, we use CP with negative angles: CP(-2π/2^k)

### Swap Gate

```
SWAP = [1  0  0  0]
       [0  0  1  0]
       [0  1  0  0]
       [0  0  0  1]
```

Exchanges states of two qubits.

---

## Quantum Phase Estimation (QPE)

The IQFT is the final step in QPE:

### QPE Algorithm

Given: Unitary U with eigenstate |ψ⟩ and eigenvalue e^(2πiθ)

```
1. Initialize: |0⟩^⊗n |ψ⟩
2. Apply Hadamards to first n qubits
3. Apply controlled-U gates: CU^(2^k)
4. Apply IQFT to first n qubits
5. Measure first n qubits → binary encoding of θ
```

The IQFT converts the phase information encoded in the quantum state into a computational basis state that can be measured.

---

## Measurement and Interpretation

### Little-Endian vs Big-Endian

**Qiskit Convention (Little-Endian):**
- Qubit 0 is the least significant bit (LSB)
- Measurement bitstring: qubit 0 appears on the LEFT

**Standard Binary (Big-Endian):**
- MSB on the left, LSB on the right

**Conversion:**
```python
little_endian = "100"  # Qiskit measurement
big_endian = little_endian[::-1]  # "001"
decimal = int(big_endian, 2)  # 1
theta = decimal / (2**n)  # 1/8 = 0.125
```

### Estimating Phase from Measurement

Given measured bitstring b = b₀b₁...bₙ₋₁ (big-endian):

```
k = Σ(i=0 to n-1) bᵢ × 2^(n-1-i)
θ_estimated = k / 2^n
```

---

## Accuracy and Precision

### Precision

The precision of phase estimation with n qubits:

```
Δθ_min = 1/2^n
```

Examples:
- n = 3: Δθ = 1/8 = 0.125
- n = 4: Δθ = 1/16 = 0.0625
- n = 10: Δθ ≈ 0.001

### Approximation Error

For non-exact phases, the approximation error:

```
|θ_actual - θ_estimated| ≤ 1/2^n
```

Best approximation: closest k/2^n to θ_actual

---

## Computational Complexity

### Gate Count

For QFT/IQFT on n qubits:

- Hadamard gates: n
- Controlled phase gates: n(n-1)/2
- Swap gates: ⌊n/2⌋
- **Total gates: O(n²)**

### Circuit Depth

- Depth: O(n²)

For comparison:
- Classical FFT: O(n × 2^n) operations
- Quantum QFT: O(n²) gates

**Exponential speedup in circuit size!**

---

## Common Applications

1. **Quantum Phase Estimation (QPE)**
   - Eigenvalue estimation
   - Quantum chemistry simulations
   - Finding periods

2. **Shor's Algorithm**
   - Integer factorization
   - Period finding subroutine

3. **Quantum Simulation**
   - Hamiltonian simulation
   - Time evolution

4. **Hidden Subgroup Problem**
   - Various algebraic problems

---

## Implementation Tips

### For Exact Phases

- Choose n such that θ = k/2^n
- Expect single bitstring output
- High measurement probability (~100%)

### For Non-Exact Phases

- Use more qubits for better approximation
- Expect probabilistic distribution
- Peak at closest representable value

### For Superpositions

- Multiple phases → multiple peaks
- Peak heights ∝ |amplitude|²
- May need many measurement shots

---

## Debugging Checklist

✓ Verify qubit ordering (little-endian vs big-endian)
✓ Check phase angles: QFT uses +θ, IQFT uses -θ
✓ Ensure swap operations are applied correctly
✓ Validate measurement interpretation
✓ Use sufficient shots for statistical accuracy

---

## Further Reading

1. Nielsen & Chuang - "Quantum Computation and Quantum Information" (Chapter 5)
2. Qiskit Textbook - Quantum Fourier Transform
3. Original paper: Quantum measurements and the Abelian Stabilizer Problem (Alexei Kitaev, 1995)

---

**Note:** This reference assumes familiarity with basic quantum computing concepts (qubits, gates, measurements, superposition).
