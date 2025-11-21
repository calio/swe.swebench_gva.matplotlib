#!/usr/bin/env python3
"""
Test script to verify that wspace and hspace work correctly in subfigures.
"""
import sys
import os

# Add the lib directory to the path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'lib'))

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np


def test_subfigure_spacing():
    """Test that wspace and hspace parameters affect subfigure positioning."""
    
    # Test case 1: wspace=0, hspace=0
    fig1 = plt.figure(figsize=(8, 8))
    figs = fig1.subfigures(2, 2, wspace=0, hspace=0)
    for fig in figs.flat:
        fig.subplots().plot([1, 2])
    
    print("Test 1: wspace=0, hspace=0")
    for i, fig in enumerate(figs.flat):
        print(f"  Subfigure {i}: bbox_relative = {fig.bbox_relative}")
    
    # Test case 2: wspace=0.5, hspace=0.5
    fig2 = plt.figure(figsize=(8, 8))
    figs2 = fig2.subfigures(2, 2, wspace=0.5, hspace=0.5)
    for fig in figs2.flat:
        fig.subplots().plot([1, 2])
    
    print("\nTest 2: wspace=0.5, hspace=0.5")
    for i, fig in enumerate(figs2.flat):
        print(f"  Subfigure {i}: bbox_relative = {fig.bbox_relative}")
    
    # The bounding boxes should be different between the two tests
    print("\nComparison:")
    print(f"Test 1 subfig 0 width: {figs.flat[0].bbox_relative.width:.4f}")
    print(f"Test 2 subfig 0 width: {figs2.flat[0].bbox_relative.width:.4f}")
    print(f"Test 1 subfig 0 height: {figs.flat[0].bbox_relative.height:.4f}")
    print(f"Test 2 subfig 0 height: {figs2.flat[0].bbox_relative.height:.4f}")
    
    # Verify the fix
    success = True
    
    if figs.flat[0].bbox_relative.width != figs2.flat[0].bbox_relative.width:
        print("\n✓ Width spacing is working!")
    else:
        print("\n✗ Width spacing is NOT working")
        success = False
    
    if figs.flat[0].bbox_relative.height != figs2.flat[0].bbox_relative.height:
        print("✓ Height spacing is working!")
    else:
        print("✗ Height spacing is NOT working")
        success = False
    
    # Verify the expected values
    # With wspace=0, hspace=0: each subfigure should be 0.5 x 0.5
    expected_width_0 = 0.5
    expected_height_0 = 0.5
    
    # With wspace=0.5, hspace=0.5: each subfigure should be 0.4 x 0.4
    expected_width_05 = 0.4
    expected_height_05 = 0.4
    
    print("\nExpected values verification:")
    print(f"Test 1 subfig 0 width: {figs.flat[0].bbox_relative.width:.4f} (expected {expected_width_0:.4f})")
    print(f"Test 2 subfig 0 width: {figs2.flat[0].bbox_relative.width:.4f} (expected {expected_width_05:.4f})")
    
    if abs(figs.flat[0].bbox_relative.width - expected_width_0) < 0.001:
        print("✓ Test 1 width is correct!")
    else:
        print("✗ Test 1 width is incorrect")
        success = False
    
    if abs(figs2.flat[0].bbox_relative.width - expected_width_05) < 0.001:
        print("✓ Test 2 width is correct!")
    else:
        print("✗ Test 2 width is incorrect")
        success = False
    
    if abs(figs.flat[0].bbox_relative.height - expected_height_0) < 0.001:
        print("✓ Test 1 height is correct!")
    else:
        print("✗ Test 1 height is incorrect")
        success = False
    
    if abs(figs2.flat[0].bbox_relative.height - expected_height_05) < 0.001:
        print("✓ Test 2 height is correct!")
    else:
        print("✗ Test 2 height is incorrect")
        success = False
    
    # Verify spacing
    print("\nSpacing verification:")
    # In test 1, subfigures should be adjacent (no gap)
    gap_x_test1 = figs.flat[1].bbox_relative.x0 - (figs.flat[0].bbox_relative.x0 + figs.flat[0].bbox_relative.width)
    gap_y_test1 = figs.flat[2].bbox_relative.y0 - (figs.flat[0].bbox_relative.y0 - figs.flat[0].bbox_relative.height)
    
    print(f"Test 1 gap in x: {gap_x_test1:.4f} (expected 0.0000)")
    print(f"Test 1 gap in y: {gap_y_test1:.4f} (expected 0.0000)")
    
    if abs(gap_x_test1) < 0.001:
        print("✓ Test 1 x spacing is correct!")
    else:
        print("✗ Test 1 x spacing is incorrect")
        success = False
    
    if abs(gap_y_test1) < 0.001:
        print("✓ Test 1 y spacing is correct!")
    else:
        print("✗ Test 1 y spacing is incorrect")
        success = False
    
    # In test 2, subfigures should have gaps
    gap_x_test2 = figs2.flat[1].bbox_relative.x0 - (figs2.flat[0].bbox_relative.x0 + figs2.flat[0].bbox_relative.width)
    gap_y_test2 = figs2.flat[2].bbox_relative.y0 - (figs2.flat[0].bbox_relative.y0 - figs2.flat[0].bbox_relative.height)
    
    print(f"Test 2 gap in x: {gap_x_test2:.4f} (expected 0.2000)")
    print(f"Test 2 gap in y: {gap_y_test2:.4f} (expected 0.2000)")
    
    if abs(gap_x_test2 - 0.2) < 0.001:
        print("✓ Test 2 x spacing is correct!")
    else:
        print("✗ Test 2 x spacing is incorrect")
        success = False
    
    if abs(gap_y_test2 - 0.2) < 0.001:
        print("✓ Test 2 y spacing is correct!")
    else:
        print("✗ Test 2 y spacing is incorrect")
        success = False
    
    return success


if __name__ == '__main__':
    try:
        success = test_subfigure_spacing()
        if success:
            print("\n✓ All tests passed!")
            sys.exit(0)
        else:
            print("\n✗ Some tests failed!")
            sys.exit(1)
    except Exception as e:
        print(f"\n✗ Error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
