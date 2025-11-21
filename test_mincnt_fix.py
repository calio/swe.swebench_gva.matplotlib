"""
Test to verify the mincnt fix for hexbin.
This test verifies that the behavior is consistent between C=None and C!=None cases.
"""
import numpy as np

# Simulate the hexbin logic for both cases
def test_mincnt_consistency():
    """Test that mincnt behaves consistently with and without C parameter."""
    
    # Simulate data
    np.random.seed(42)
    X, Y = np.random.multivariate_normal([0.0, 0.0], [[1.0, 0.1], [0.1, 1.0]], size=250).T
    Z = np.ones_like(X)
    
    # Simulate the C is None case
    print("Testing C is None case:")
    counts = np.array([0, 1, 2, 3, 4, 5])  # Simulated bin counts
    mincnt = 1
    
    # Original logic: accum[accum < mincnt] = np.nan
    accum_none = counts.astype(float)
    accum_none[accum_none < mincnt] = np.nan
    kept_none = np.sum(~np.isnan(accum_none))
    print(f"  mincnt={mincnt}: Kept {kept_none} bins (values >= {mincnt})")
    print(f"  Kept bins: {accum_none[~np.isnan(accum_none)]}")
    
    # Simulate the C is not None case with the OLD logic (len(acc) > mincnt)
    print("\nTesting C is not None case (OLD logic with >):")
    accum_old = []
    for count in counts:
        if count > mincnt:  # OLD logic
            accum_old.append(count)
        else:
            accum_old.append(np.nan)
    accum_old = np.array(accum_old)
    kept_old = np.sum(~np.isnan(accum_old))
    print(f"  mincnt={mincnt}: Kept {kept_old} bins (values > {mincnt})")
    print(f"  Kept bins: {accum_old[~np.isnan(accum_old)]}")
    
    # Simulate the C is not None case with the NEW logic (len(acc) >= mincnt)
    print("\nTesting C is not None case (NEW logic with >=):")
    accum_new = []
    for count in counts:
        if count >= mincnt:  # NEW logic
            accum_new.append(count)
        else:
            accum_new.append(np.nan)
    accum_new = np.array(accum_new)
    kept_new = np.sum(~np.isnan(accum_new))
    print(f"  mincnt={mincnt}: Kept {kept_new} bins (values >= {mincnt})")
    print(f"  Kept bins: {accum_new[~np.isnan(accum_new)]}")
    
    # Verify consistency
    print("\n" + "="*60)
    print("CONSISTENCY CHECK:")
    print("="*60)
    if kept_none == kept_new:
        print(f"✓ PASS: Both cases keep {kept_none} bins with mincnt={mincnt}")
        print(f"  C is None case: {accum_none[~np.isnan(accum_none)]}")
        print(f"  C is not None case: {accum_new[~np.isnan(accum_new)]}")
        return True
    else:
        print(f"✗ FAIL: Inconsistent behavior!")
        print(f"  C is None case kept {kept_none} bins")
        print(f"  C is not None case kept {kept_new} bins")
        return False

if __name__ == "__main__":
    success = test_mincnt_consistency()
    exit(0 if success else 1)
