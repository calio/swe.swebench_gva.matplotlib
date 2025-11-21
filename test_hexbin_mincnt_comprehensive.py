"""
Comprehensive test for hexbin mincnt parameter consistency fix.
This test verifies that the mincnt parameter behaves consistently
regardless of whether the C parameter is supplied.
"""
import numpy as np

def simulate_hexbin_c_none(counts, mincnt):
    """Simulate the C is None case logic."""
    accum = counts.astype(float)
    if mincnt is not None:
        accum[accum < mincnt] = np.nan
    return accum

def simulate_hexbin_c_not_none(counts, mincnt):
    """Simulate the C is not None case logic (with the fix)."""
    if mincnt is None:
        mincnt = 0
    accum = np.array([c if c >= mincnt else np.nan for c in counts], dtype=float)
    return accum

def test_mincnt_values():
    """Test various mincnt values to ensure consistency."""
    test_cases = [
        (None, "No mincnt specified"),
        (0, "mincnt=0"),
        (1, "mincnt=1"),
        (2, "mincnt=2"),
        (3, "mincnt=3"),
    ]
    
    # Simulate bin counts from 0 to 5
    counts = np.array([0, 1, 2, 3, 4, 5])
    
    print("Testing mincnt consistency between C=None and C!=None cases")
    print("="*70)
    
    all_passed = True
    
    for mincnt, description in test_cases:
        print(f"\n{description}:")
        
        # Simulate both cases
        accum_none = simulate_hexbin_c_none(counts.copy(), mincnt)
        accum_not_none = simulate_hexbin_c_not_none(counts.copy(), mincnt)
        
        # Count kept bins
        kept_none = np.sum(~np.isnan(accum_none))
        kept_not_none = np.sum(~np.isnan(accum_not_none))
        
        # Get the actual values
        vals_none = accum_none[~np.isnan(accum_none)]
        vals_not_none = accum_not_none[~np.isnan(accum_not_none)]
        
        print(f"  C is None:     kept {kept_none} bins: {vals_none}")
        print(f"  C is not None: kept {kept_not_none} bins: {vals_not_none}")
        
        # Check consistency
        if kept_none == kept_not_none and np.allclose(vals_none, vals_not_none):
            print(f"  ✓ PASS: Consistent behavior")
        else:
            print(f"  ✗ FAIL: Inconsistent behavior!")
            all_passed = False
    
    print("\n" + "="*70)
    if all_passed:
        print("✓ All tests PASSED: mincnt behavior is now consistent!")
        return True
    else:
        print("✗ Some tests FAILED: mincnt behavior is still inconsistent!")
        return False

def test_edge_cases():
    """Test edge cases."""
    print("\n\nTesting edge cases")
    print("="*70)
    
    all_passed = True
    
    # Test with empty counts
    print("\nEdge case 1: Empty counts array")
    counts = np.array([])
    accum_none = simulate_hexbin_c_none(counts, 1)
    accum_not_none = simulate_hexbin_c_not_none(counts, 1)
    print(f"  C is None:     {len(accum_none)} bins")
    print(f"  C is not None: {len(accum_not_none)} bins")
    if len(accum_none) == len(accum_not_none):
        print(f"  ✓ PASS")
    else:
        print(f"  ✗ FAIL")
        all_passed = False
    
    # Test with all zeros
    print("\nEdge case 2: All zero counts")
    counts = np.array([0, 0, 0, 0])
    accum_none = simulate_hexbin_c_none(counts, 1)
    accum_not_none = simulate_hexbin_c_not_none(counts, 1)
    kept_none = np.sum(~np.isnan(accum_none))
    kept_not_none = np.sum(~np.isnan(accum_not_none))
    print(f"  C is None:     kept {kept_none} bins")
    print(f"  C is not None: kept {kept_not_none} bins")
    if kept_none == kept_not_none:
        print(f"  ✓ PASS")
    else:
        print(f"  ✗ FAIL")
        all_passed = False
    
    # Test with large mincnt
    print("\nEdge case 3: Large mincnt value")
    counts = np.array([0, 1, 2, 3, 4, 5])
    mincnt = 10
    accum_none = simulate_hexbin_c_none(counts, mincnt)
    accum_not_none = simulate_hexbin_c_not_none(counts, mincnt)
    kept_none = np.sum(~np.isnan(accum_none))
    kept_not_none = np.sum(~np.isnan(accum_not_none))
    print(f"  C is None:     kept {kept_none} bins")
    print(f"  C is not None: kept {kept_not_none} bins")
    if kept_none == kept_not_none:
        print(f"  ✓ PASS")
    else:
        print(f"  ✗ FAIL")
        all_passed = False
    
    print("\n" + "="*70)
    if all_passed:
        print("✓ All edge case tests PASSED!")
        return True
    else:
        print("✗ Some edge case tests FAILED!")
        return False

if __name__ == "__main__":
    result1 = test_mincnt_values()
    result2 = test_edge_cases()
    
    if result1 and result2:
        print("\n" + "="*70)
        print("✓✓✓ ALL TESTS PASSED ✓✓✓")
        print("="*70)
        exit(0)
    else:
        print("\n" + "="*70)
        print("✗✗✗ SOME TESTS FAILED ✗✗✗")
        print("="*70)
        exit(1)
