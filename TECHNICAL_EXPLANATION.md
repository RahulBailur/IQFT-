# Inverse Quantum Fourier Transform (IQFT) - Technical Explanation

This document provides a technical overview of the Inverse Quantum Fourier Transform (IQFT) implementation in this project. It explains the mathematical concepts, the circuit structure, and the four test cases used to verify the implementation.

## 1. Concept Overview

The **Quantum Fourier Transform (QFT)** is the quantum analogue of the discrete Fourier transform. It transforms a state from the computational basis to the Fourier basis.

The **Inverse Quantum Fourier Transform (IQFT)** performs the reverse operation, transforming a state from the Fourier basis back to the computational basis. This is crucial for algorithms like **Quantum Phase Estimation (QPE)**, where phase information encoded in coefficients is mapped to measurable bitstrings.

### Mathematical Definition

For a state $|x\rangle$ where $x$ is an integer $0 \le x < N$ (with $N=2^n$):

$$
QFT|x\rangle = \frac{1}{\sqrt{N}} \sum_{y=0}^{N-1} e^{2\pi i xy / N} |y\rangle
$$

The IQFT simply reverses the sign of the phase:

$$
IQFT|y\rangle = \frac{1}{\sqrt{N}} \sum_{x=0}^{N-1} e^{-2\pi i xy / N} |x\rangle
$$

## 2. Circuit Architecture

The IQFT circuit consists of two main components:
1.  **Hadamard Gates ($H$)**: Create/reverse superposition.
2.  **Controlled Phase Rotations ($CP(\theta)$)**: Add/remove relative phases.

### IQFT Circuit Diagram (3 Qubits)

Here is a visual representation of how the IQFT circuit is constructed for 3 qubits. Note the reverse order of operations compared to QFT.

```mermaid
graph LR
    subgraph Inputs
    q0["q0"]
    q1["q1"]
    q2["q2"]
    end

    subgraph "Swap Layer"
    sw1[SWAP q0, q2]
    end

    subgraph "Qubit 2 (MSB) Operations"
    h2[H]
    cp21["CP(-π/2) from q1"]
    cp20["CP(-π/4) from q0"]
    end

    subgraph "Qubit 1 Operations"
    h1[H]
    cp10["CP(-π/2) from q0"]
    end

    subgraph "Qubit 0 (LSB) Operations"
    h0[H]
    end

    Inputs --> sw1
    sw1 --> h2
    sw1 --> cp21
    sw1 --> cp20
    
    h2 --> h1
    cp21 --> h1
    cp20 --> h1
    
    h1 --> cp10
    cp10 --> h0
    
    h0 --> Output[Measured State]
```

### Flow of Information

```mermaid
sequenceDiagram
    participant State as Quantum State
    participant QFT as QFT Operation
    participant Phase as Phase Encoding
    participant IQFT as IQFT Operation
    participant Measure as Measurement

    State->>QFT: Initial State |0...0>
    QFT->>Phase: Fourier Basis State
    Note over Phase: Encodes phase θ into coefficients
    Phase->>IQFT: Phase-Encoded State
    IQFT->>Measure: Recovers Computational Basis |θ>
    Measure->>State: Collapse to bitstring
```

## 3. Test Cases Explained

This project implements four specific test cases to validate the IQFT.

### Case 1: Exact Binary Phase (`case1_exact_binary.py`)
-   **Goal**: Decode a phase that can be *exactly* represented by the qubits.
-   **Input**: $\theta = 1/8$
-   **Qubits**: $n=3$
-   **Process**:
    1.  Start in state $|1\rangle$.
    2.  Apply QFT.
    3.  Apply phase rotation $e^{2\pi i (1/8)}$.
    4.  Apply IQFT.
-   **Result**: Measures `001` (binary for 1) $\rightarrow$ $1/2^3 = 1/8$.

### Case 2: Exact Binary Phase with $k=5$ (`case2_exact_binary_k5.py`)
-   **Goal**: Verify with a different integer value.
-   **Input**: $\theta = 5/16$
-   **Qubits**: $n=4$
-   **Process**:
    1.  Start in $|4\rangle$.
    2.  Apply QFT.
    3.  Phase encode $\theta = 5/16$.
    4.  Apply IQFT.
-   **Result**: Measures `0101` (binary for 5) $\rightarrow$ $5/2^4 = 5/16$.

### Case 3: Non-Exact Phase (`case3_non_exact.py`)
-   **Goal**: Demonstrate approximation when $\theta$ is between representable values.
-   **Input**: $\theta = 0.3$
-   **Qubits**: $n=3$
-   **Phase Detail**:
    -   Available states: $0.125, 0.250, 0.375, \dots$
    -   $0.3$ is between $0.250$ (2/8) and $0.375$ (3/8).
-   **Result**: Probabilistic output peaking at `010` (0.25).

### Case 4: Superposition (`case4_superposition.py`)
-   **Goal**: Decode a superposition of two different phases.
-   **Input**: $\sqrt{0.75}|\phi_1\rangle + \sqrt{0.25}|\phi_2\rangle$
    -   $\theta_1 = 3/8$
    -   $\theta_2 = 7/8$
-   **Result**: Measures both peaks:
    -   `011` (3/8) with ~75% probability.
    -   `111` (7/8) with ~25% probability.

## 4. Scalability: Moving to 8 Qubits

The current implementation uses 3-4 qubits. Upgrading to 8 qubits (as proposed in the project plan) significantly increases precision.

| Feature | 3 Qubits | 8 Qubits |
| :--- | :--- | :--- |
| **States** | $2^3 = 8$ | $2^8 = 256$ |
| **Precision** | $1/8 = 0.125$ | $1/256 \approx 0.0039$ |
| **Error** | High for non-binary phases | Very Low (< 0.4%) |

### 8-Qubit Visual
With 8 qubits, the phase circle is divided into 256 slices instead of just 8, allowing for much smoother approximation of continuous phase values.

```mermaid
pie title Phase Precision Comparison
    "3 Qubits (8 slices)" : 8
    "8 Qubits (256 slices)" : 256
```

## 5. Usage

To run the full suite of tests:

```bash
python main.py
```

To run individual cases:

```bash
python case1_exact_binary.py
python case2_exact_binary_k5.py
# ... etc
```
