"""
Main execution script for IQFT Implementation Project

This script runs all four test cases demonstrating the Inverse Quantum
Fourier Transform (IQFT) for different scenarios.

Author: IQFT Project
Date: 2025
"""

import sys
from case1_exact_binary import case1_exact_binary
from case2_exact_binary_k5 import case2_exact_binary_k5
from case3_non_exact import case3_non_exact
from case4_superposition import case4_superposition, case4_superposition_advanced


def print_header():
    """Print project header."""
    print("\n")
    print("+" + "=" * 78 + "+")
    print("|" + " " * 78 + "|")
    print("|" + "  INVERSE QUANTUM FOURIER TRANSFORM (IQFT) IMPLEMENTATION".center(78) + "|")
    print("|" + "  Testing IQFT for Different Cases".center(78) + "|")
    print("|" + " " * 78 + "|")
    print("+" + "=" * 78 + "+")
    print("\n")


def print_introduction():
    """Print introduction to the project."""
    print("This project demonstrates the Inverse Quantum Fourier Transform (IQFT)")
    print("and its application in quantum phase estimation.")
    print()
    print("The IQFT is used to decode phase information that has been encoded")
    print("in a quantum state using the Quantum Fourier Transform (QFT).")
    print()
    print("We test four different cases:")
    print("  1. Exact binary phase (theta = 1/8, n = 3)")
    print("  2. Exact binary phase with k = 5 (theta = 5/16, n = 4)")
    print("  3. Non-exact phase (theta = 0.3, n = 3)")
    print("  4. Superposition of eigenstates (theta in {3/8, 7/8}, n = 3)")
    print()
    print("-" * 80)
    print()


def run_all_cases():
    """Execute all test cases."""
    print_header()
    print_introduction()

    results = {}

    # Run Case 1
    try:
        print("\n" + ">" * 40 + "\n")
        counts1, theta1 = case1_exact_binary()
        results['case1'] = {'counts': counts1, 'theta': theta1}
        print("Case 1 completed successfully!\n")
    except Exception as e:
        print(f"Error in Case 1: {e}\n")
        results['case1'] = {'error': str(e)}

    # Run Case 2
    try:
        print("\n" + ">" * 40 + "\n")
        counts2, theta2 = case2_exact_binary_k5()
        results['case2'] = {'counts': counts2, 'theta': theta2}
        print("Case 2 completed successfully!\n")
    except Exception as e:
        print(f"Error in Case 2: {e}\n")
        results['case2'] = {'error': str(e)}

    # Run Case 3
    try:
        print("\n" + ">" * 40 + "\n")
        counts3, theta3 = case3_non_exact()
        results['case3'] = {'counts': counts3, 'theta': theta3}
        print("Case 3 completed successfully!\n")
    except Exception as e:
        print(f"Error in Case 3: {e}\n")
        results['case3'] = {'error': str(e)}

    # Run Case 4
    try:
        print("\n" + ">" * 40 + "\n")
        counts4 = case4_superposition()
        results['case4'] = {'counts': counts4}
        print("Case 4 completed successfully!\n")

        # Run advanced version
        print("\n" + ">" * 40 + "\n")
        counts4_adv = case4_superposition_advanced()
        results['case4_advanced'] = {'counts': counts4_adv}
        print("Case 4 (Advanced) completed successfully!\n")
    except Exception as e:
        print(f"Error in Case 4: {e}\n")
        results['case4'] = {'error': str(e)}

    return results


def print_summary(results):
    """Print summary of all results."""
    print("\n")
    print("+" + "=" * 78 + "+")
    print("|" + " SUMMARY OF RESULTS ".center(78) + "|")
    print("+" + "=" * 78 + "+")
    print()

    for case, result in results.items():
        if 'error' in result:
            print(f"{case.upper()}: X ERROR - {result['error']}")
        else:
            print(f"{case.upper()}: [SUCCESS]")
            if 'theta' in result:
                print(f"  Estimated theta = {result['theta']:.4f}")
            print(f"  Measurement outcomes: {len(result['counts'])} unique states")
        print()

    print("=" * 80)
    print()
    print("All test cases completed!")
    print()
    print("For detailed analysis of each case, review the output above.")
    print()


def main():
    """Main entry point."""
    try:
        results = run_all_cases()
        print_summary(results)

        print("\n" + "=" * 80)
        print("Project completed successfully!")
        print("=" * 80 + "\n")

        return 0

    except KeyboardInterrupt:
        print("\n\nExecution interrupted by user.")
        return 1
    except Exception as e:
        print(f"\n\nUnexpected error: {e}")
        import traceback
        traceback.print_exc()
        return 1


if __name__ == "__main__":
    sys.exit(main())
