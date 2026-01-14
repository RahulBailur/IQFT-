# Getting Started with IQFT Project

## Welcome!

This guide will help you get up and running with the Inverse Quantum Fourier Transform (IQFT) implementation project in just a few minutes.

---

## Prerequisites

Before you begin, ensure you have:

- **Python 3.9 or higher** installed
- **pip** package manager
- **Internet connection** (for installing dependencies)

### Check Python Version

```bash
python --version
```

Should show Python 3.9.x or higher.

---

## Installation

### Method 1: Quick Start (Recommended)

#### On Windows:
Double-click `quickstart.bat` or run from command prompt:
```bash
quickstart.bat
```

#### On Linux/Mac:
```bash
chmod +x quickstart.sh
./quickstart.sh
```

This will automatically:
1. Set up the virtual environment
2. Install all dependencies
3. Verify the installation
4. Run all test cases

### Method 2: Manual Installation

#### Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

#### Step 2: Verify Installation

```bash
python verify_installation.py
```

You should see all checks passing:
```
✓ Python 3.x.x (OK)
✓ Qiskit x.x.x installed
✓ Qiskit Aer x.x.x installed
✓ NumPy x.x.x installed
✓ Circuit simulation successful
✓ IQFT core module imported successfully

All checks passed! Your environment is ready.
```

#### Step 3: Run the Project

```bash
python main.py
```

---

## First Run

When you run `main.py`, you'll see:

1. **Project Header** - Introduction and overview
2. **Case 1** - Exact binary phase (θ = 1/8)
3. **Case 2** - Exact binary phase (θ = 5/16)
4. **Case 3** - Non-exact phase (θ = 0.3)
5. **Case 4** - Superposition of eigenstates
6. **Summary** - Results from all cases

Expected runtime: ~30-60 seconds

---

## Understanding Your First Results

### Case 1 Output Explained

```
CASE 1: EXACT BINARY PHASE
Parameters:
  n = 3 qubits
  eigenstate = |1⟩
  θ = 0.125 = 1/8

Measurement Results:
  Counts: {'100': 1024}

Most frequent bitstring: '100' (little-endian)
Big-endian representation: '001'
Estimated θ = 0.125

✓ RESULT: EXACT MATCH!
```

**What this means:**
- All 1024 measurement shots gave the same result
- The bitstring '100' represents the phase θ = 1/8
- IQFT successfully decoded the exact phase

---

## Next Steps

### 1. Explore Individual Cases

Run each case separately to focus on specific scenarios:

```bash
python case1_exact_binary.py
python case2_exact_binary_k5.py
python case3_non_exact.py
python case4_superposition.py
```

### 2. Visualize the Circuits

See what the quantum circuits look like:

```bash
python visualize_circuits.py
```

This will show you:
- QFT circuit structure
- IQFT circuit structure
- Complete circuit for Case 1
- Gate count statistics

### 3. Read the Theory

Open `theory_reference.md` to understand:
- Mathematical formulas
- Circuit implementation details
- Phase encoding principles
- Measurement interpretation

### 4. Experiment!

Try modifying the cases:

**Example: Change the phase in Case 3**

Edit `case3_non_exact.py`:
```python
theta = 0.3  # Change to 0.5, 0.7, etc.
```

**Example: Use more qubits**

Edit any case file:
```python
n = 3  # Change to 4, 5, etc.
```

---

## Project Structure at a Glance

```
Your IQFT Project
│
├── Start Here
│   ├── GETTING_STARTED.md .......... This file
│   ├── README.md ................... Main documentation
│   └── quickstart.bat/sh ........... Quick setup scripts
│
├── Run These
│   ├── main.py ..................... Run all cases
│   ├── verify_installation.py ...... Check setup
│   └── visualize_circuits.py ....... View circuits
│
├── Test Cases
│   ├── case1_exact_binary.py ....... θ = 1/8
│   ├── case2_exact_binary_k5.py .... θ = 5/16
│   ├── case3_non_exact.py .......... θ = 0.3
│   └── case4_superposition.py ...... Superposition
│
├── Learn More
│   ├── theory_reference.md ......... Formulas and theory
│   └── PROJECT_OVERVIEW.md ......... Complete guide
│
└── Core Code
    └── iqft_core.py ................ QFT and IQFT implementation
```

---

## Common First-Time Questions

### Q: What is IQFT?
**A:** The Inverse Quantum Fourier Transform is a quantum algorithm that converts phase information encoded in a quantum state into measurable classical bits.

### Q: Why do the bitstrings look backwards?
**A:** Qiskit uses "little-endian" notation where the least significant bit appears first. Reverse the string to get standard binary notation.

### Q: What does "exact binary phase" mean?
**A:** A phase that can be perfectly represented as a fraction k/2^n with n qubits. For example, 1/8 is exact with 3 qubits.

### Q: Why does Case 3 give an approximate result?
**A:** Because θ = 0.3 cannot be exactly represented with 3 qubits. The IQFT finds the closest representable value (0.25).

### Q: Can I run this on real quantum hardware?
**A:** Yes! You can modify the code to use IBM Quantum hardware by changing the backend. Check Qiskit documentation for details.

---

## Troubleshooting

### Problem: "ModuleNotFoundError: No module named 'qiskit'"
**Solution:**
```bash
pip install qiskit qiskit-aer
```

### Problem: "Python version too old"
**Solution:** Upgrade to Python 3.9 or higher:
- Windows: Download from python.org
- Mac: `brew install python@3.9`
- Linux: `sudo apt install python3.9`

### Problem: Slow execution
**Solution:** This is normal for quantum simulation. For faster testing:
- Reduce shots: Change `shots=1024` to `shots=100`
- Use fewer qubits in test cases

### Problem: Different results each run (Case 4)
**Solution:** This is expected! Case 4 involves quantum superposition, which produces probabilistic results.

---

## Tips for Learning

### 1. Start Simple
- Run `main.py` first to see everything work
- Then explore individual cases
- Read the output carefully

### 2. Understand the Output
- Little-endian vs big-endian notation
- Converting bitstrings to phases
- Probabilistic vs deterministic results

### 3. Experiment
- Change phase values
- Add more qubits
- Modify measurement shots

### 4. Read the Theory
- `theory_reference.md` explains the math
- Comments in code explain implementation
- README has high-level overview

---

## What You'll Learn

After working through this project, you'll understand:

✓ How quantum circuits are constructed
✓ What the Quantum Fourier Transform does
✓ How phase information is encoded in quantum states
✓ How IQFT decodes phase information
✓ The difference between exact and approximate quantum computation
✓ How superposition affects quantum measurements
✓ Basics of quantum phase estimation

---

## Getting Help

### Resources in This Project
1. `README.md` - Project overview and documentation
2. `theory_reference.md` - Mathematical details
3. `PROJECT_OVERVIEW.md` - Complete project guide
4. Code comments - Detailed explanations

### External Resources
- **Qiskit Documentation**: https://qiskit.org/documentation/
- **Qiskit Textbook**: https://qiskit.org/textbook/
- **Quantum Fourier Transform Tutorial**: Available in Qiskit textbook

---

## Your Learning Path

```
Day 1: Setup and First Run
├── Install dependencies
├── Run main.py
└── Observe all 4 cases

Day 2: Understanding
├── Read theory_reference.md
├── Run visualize_circuits.py
└── Study individual cases

Day 3: Experimentation
├── Modify phase values
├── Change qubit counts
└── Create custom test cases

Day 4+: Advanced Topics
├── Understand superposition (Case 4)
├── Explore QPE algorithm
└── Try on real quantum hardware
```

---

## Success Criteria

You've successfully completed the project when you can:

- [ ] Run all test cases without errors
- [ ] Explain what IQFT does
- [ ] Convert bitstrings to phase values
- [ ] Understand why Case 3 is approximate
- [ ] Explain the difference between Cases 1-3 and Case 4
- [ ] Modify test cases to use different parameters

---

## Quick Reference Commands

```bash
# Run everything
python main.py

# Check installation
python verify_installation.py

# View circuits
python visualize_circuits.py

# Run specific case
python case1_exact_binary.py

# Install dependencies
pip install -r requirements.txt
```

---

## Ready to Start!

Run this command to begin your quantum computing journey:

```bash
python main.py
```

Enjoy exploring the Inverse Quantum Fourier Transform!

---

**Need help?** Check:
1. This file for getting started
2. `README.md` for project details
3. `theory_reference.md` for theory
4. `PROJECT_OVERVIEW.md` for complete guide

**Happy quantum computing!** 🚀
