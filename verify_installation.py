"""
Installation Verification Script

This script verifies that all required packages are properly installed
and that the Qiskit environment is correctly configured.
"""

import sys


def check_python_version():
    """Check if Python version is 3.9 or higher."""
    print("Checking Python version...")
    version = sys.version_info
    if version.major >= 3 and version.minor >= 9:
        print(f"  ✓ Python {version.major}.{version.minor}.{version.micro} (OK)")
        return True
    else:
        print(f"  ✗ Python {version.major}.{version.minor}.{version.micro} (Required: 3.9+)")
        return False


def check_qiskit():
    """Check if Qiskit is installed."""
    print("\nChecking Qiskit installation...")
    try:
        import qiskit
        version = qiskit.__version__
        print(f"  ✓ Qiskit {version} installed")
        return True
    except ImportError:
        print("  ✗ Qiskit not found")
        print("    Install with: pip install qiskit")
        return False


def check_qiskit_aer():
    """Check if Qiskit Aer is installed."""
    print("\nChecking Qiskit Aer installation...")
    try:
        import qiskit_aer
        version = qiskit_aer.__version__
        print(f"  ✓ Qiskit Aer {version} installed")
        return True
    except ImportError:
        print("  ✗ Qiskit Aer not found")
        print("    Install with: pip install qiskit-aer")
        return False


def check_numpy():
    """Check if NumPy is installed."""
    print("\nChecking NumPy installation...")
    try:
        import numpy as np
        version = np.__version__
        print(f"  ✓ NumPy {version} installed")
        return True
    except ImportError:
        print("  ✗ NumPy not found")
        print("    Install with: pip install numpy")
        return False


def test_basic_circuit():
    """Test creating and running a basic quantum circuit."""
    print("\nTesting basic quantum circuit...")
    try:
        from qiskit import QuantumCircuit, transpile
        from qiskit_aer import AerSimulator

        # Create simple circuit
        qc = QuantumCircuit(2, 2)
        qc.h(0)
        qc.cx(0, 1)
        qc.measure([0, 1], [0, 1])

        # Simulate
        simulator = AerSimulator()
        compiled = transpile(qc, simulator)
        job = simulator.run(compiled, shots=100)
        result = job.result()
        counts = result.get_counts()

        print(f"  ✓ Circuit simulation successful")
        print(f"    Test results: {counts}")
        return True
    except Exception as e:
        print(f"  ✗ Circuit simulation failed: {e}")
        return False


def test_iqft_import():
    """Test importing the IQFT core module."""
    print("\nTesting IQFT module import...")
    try:
        from iqft_core import qft, iqft, create_eigenstate
        print("  ✓ IQFT core module imported successfully")
        return True
    except ImportError as e:
        print(f"  ✗ Failed to import IQFT module: {e}")
        return False


def main():
    """Run all verification checks."""
    print("=" * 60)
    print("IQFT Project - Installation Verification")
    print("=" * 60)

    checks = [
        check_python_version(),
        check_qiskit(),
        check_qiskit_aer(),
        check_numpy(),
        test_basic_circuit(),
        test_iqft_import()
    ]

    print("\n" + "=" * 60)
    print("VERIFICATION SUMMARY")
    print("=" * 60)

    passed = sum(checks)
    total = len(checks)

    print(f"\nPassed: {passed}/{total} checks")

    if all(checks):
        print("\n✓ All checks passed! Your environment is ready.")
        print("\nYou can now run the main script:")
        print("  python main.py")
        return 0
    else:
        print("\n✗ Some checks failed. Please install missing dependencies:")
        print("  pip install -r requirements.txt")
        return 1


if __name__ == "__main__":
    sys.exit(main())
