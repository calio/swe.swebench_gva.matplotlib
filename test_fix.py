#!/usr/bin/env python
"""Test script to verify the fix for all-nan bar data."""

import sys
import numpy as np

# Add the lib directory to the path
sys.path.insert(0, '/Users/calio/swebench_gva/matplotlib__matplotlib-24149/lib')

import matplotlib
matplotlib.use('Agg')  # Use non-interactive backend
import matplotlib.pyplot as plt

def test_bar_all_nan():
    """Test that bar() handles all-nan data without raising StopIteration."""
    print("Testing bar with all-nan data...")
    
    try:
        # Test 1: all-nan x values
        print("  Test 1: ax.bar([np.nan], [1.0])")
        f, ax = plt.subplots()
        bars = ax.bar([np.nan], [1.0])
        assert len(bars) == 1, f"Expected 1 bar, got {len(bars)}"
        print("    ✓ PASSED")
        plt.close(f)
        
        # Test 2: all-nan y values
        print("  Test 2: ax.bar([1.0], [np.nan])")
        f, ax = plt.subplots()
        bars = ax.bar([1.0], [np.nan])
        assert len(bars) == 1, f"Expected 1 bar, got {len(bars)}"
        print("    ✓ PASSED")
        plt.close(f)
        
        # Test 3: all-nan x and y values
        print("  Test 3: ax.bar([np.nan], [np.nan])")
        f, ax = plt.subplots()
        bars = ax.bar([np.nan], [np.nan])
        assert len(bars) == 1, f"Expected 1 bar, got {len(bars)}"
        print("    ✓ PASSED")
        plt.close(f)
        
        # Test 4: multiple all-nan values
        print("  Test 4: ax.bar([np.nan, np.nan], [np.nan, np.nan])")
        f, ax = plt.subplots()
        bars = ax.bar([np.nan, np.nan], [np.nan, np.nan])
        assert len(bars) == 2, f"Expected 2 bars, got {len(bars)}"
        print("    ✓ PASSED")
        plt.close(f)
        
        # Test 5: mixed nan and valid values
        print("  Test 5: ax.bar([np.nan, 1.0], [1.0, 2.0])")
        f, ax = plt.subplots()
        bars = ax.bar([np.nan, 1.0], [1.0, 2.0])
        assert len(bars) == 2, f"Expected 2 bars, got {len(bars)}"
        print("    ✓ PASSED")
        plt.close(f)
        
        print("\n✓ All tests PASSED!")
        return True
        
    except Exception as e:
        print(f"\n✗ Test FAILED with error: {type(e).__name__}: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    success = test_bar_all_nan()
    sys.exit(0 if success else 1)
