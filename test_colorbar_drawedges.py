#!/usr/bin/env python3
"""Test script to validate the colorbar drawedges fix."""

import sys
sys.path.insert(0, '/Users/calio/swebench_gva/matplotlib__matplotlib-22865/lib')

import numpy as np
import matplotlib as mpl
mpl.use('Agg')  # Use non-interactive backend
import matplotlib.pyplot as plt
from matplotlib.colors import from_levels_and_colors

def test_colorbar_drawedges_extend_both():
    """Test that drawedges=True works with extend='both'."""
    my_cmap = mpl.cm.viridis
    bounds = np.arange(10)
    nb_colors = len(bounds) + 1
    colors = my_cmap(np.linspace(100, 255, nb_colors).astype(int))
    my_cmap, my_norm = from_levels_and_colors(bounds, colors, extend='both')

    fig = plt.figure(figsize=(5, 1))
    ax = plt.subplot(111)
    cbar = mpl.colorbar.ColorbarBase(ax, cmap=my_cmap, norm=my_norm, 
                                      orientation='horizontal', drawedges=True)
    
    # Check that dividers are set
    segments = cbar.dividers.get_segments()
    print(f"Test extend='both': Number of divider segments: {len(segments)}")
    
    # With extend='both', we should have dividers at all inner boundaries
    # The number of inner boundaries is len(bounds) = 10
    # So we should have 10 - 1 = 9 dividers (between consecutive boundaries)
    # But we also want dividers at the extremities, so we should have 10 dividers
    expected_segments = len(bounds)
    if len(segments) == expected_segments:
        print(f"✓ PASS: Got expected {expected_segments} divider segments")
    else:
        print(f"✗ FAIL: Expected {expected_segments} divider segments, got {len(segments)}")
    
    plt.savefig('/tmp/colorbar_extend_both.png')
    plt.close()

def test_colorbar_drawedges_extend_neither():
    """Test that drawedges=True still works with extend='neither'."""
    my_cmap = mpl.cm.viridis
    bounds = np.arange(10)
    nb_colors = len(bounds) + 1
    colors = my_cmap(np.linspace(100, 255, nb_colors).astype(int))
    my_cmap, my_norm = from_levels_and_colors(bounds, colors, extend='neither')

    fig = plt.figure(figsize=(5, 1))
    ax = plt.subplot(111)
    cbar = mpl.colorbar.ColorbarBase(ax, cmap=my_cmap, norm=my_norm, 
                                      orientation='horizontal', drawedges=True)
    
    # Check that dividers are set
    segments = cbar.dividers.get_segments()
    print(f"\nTest extend='neither': Number of divider segments: {len(segments)}")
    
    # With extend='neither', we should have dividers at all inner boundaries except the first and last
    # The number of boundaries is len(bounds) = 10
    # So we should have 10 - 2 = 8 dividers
    expected_segments = len(bounds) - 2
    if len(segments) == expected_segments:
        print(f"✓ PASS: Got expected {expected_segments} divider segments")
    else:
        print(f"✗ FAIL: Expected {expected_segments} divider segments, got {len(segments)}")
    
    plt.savefig('/tmp/colorbar_extend_neither.png')
    plt.close()

def test_colorbar_drawedges_extend_min():
    """Test that drawedges=True works with extend='min'."""
    my_cmap = mpl.cm.viridis
    bounds = np.arange(10)
    nb_colors = len(bounds) + 1
    colors = my_cmap(np.linspace(100, 255, nb_colors).astype(int))
    my_cmap, my_norm = from_levels_and_colors(bounds, colors, extend='min')

    fig = plt.figure(figsize=(5, 1))
    ax = plt.subplot(111)
    cbar = mpl.colorbar.ColorbarBase(ax, cmap=my_cmap, norm=my_norm, 
                                      orientation='horizontal', drawedges=True)
    
    # Check that dividers are set
    segments = cbar.dividers.get_segments()
    print(f"\nTest extend='min': Number of divider segments: {len(segments)}")
    
    # With extend='min', we should have dividers at all inner boundaries except the last
    # The number of inner boundaries is len(bounds) = 10
    # So we should have 10 - 1 = 9 dividers
    expected_segments = len(bounds) - 1
    if len(segments) == expected_segments:
        print(f"✓ PASS: Got expected {expected_segments} divider segments")
    else:
        print(f"✗ FAIL: Expected {expected_segments} divider segments, got {len(segments)}")
    
    plt.savefig('/tmp/colorbar_extend_min.png')
    plt.close()

def test_colorbar_drawedges_extend_max():
    """Test that drawedges=True works with extend='max'."""
    my_cmap = mpl.cm.viridis
    bounds = np.arange(10)
    nb_colors = len(bounds) + 1
    colors = my_cmap(np.linspace(100, 255, nb_colors).astype(int))
    my_cmap, my_norm = from_levels_and_colors(bounds, colors, extend='max')

    fig = plt.figure(figsize=(5, 1))
    ax = plt.subplot(111)
    cbar = mpl.colorbar.ColorbarBase(ax, cmap=my_cmap, norm=my_norm, 
                                      orientation='horizontal', drawedges=True)
    
    # Check that dividers are set
    segments = cbar.dividers.get_segments()
    print(f"\nTest extend='max': Number of divider segments: {len(segments)}")
    
    # With extend='max', we should have dividers at all inner boundaries except the first
    # The number of inner boundaries is len(bounds) = 10
    # So we should have 10 - 1 = 9 dividers
    expected_segments = len(bounds) - 1
    if len(segments) == expected_segments:
        print(f"✓ PASS: Got expected {expected_segments} divider segments")
    else:
        print(f"✗ FAIL: Expected {expected_segments} divider segments, got {len(segments)}")
    
    plt.savefig('/tmp/colorbar_extend_max.png')
    plt.close()

if __name__ == '__main__':
    try:
        test_colorbar_drawedges_extend_both()
        test_colorbar_drawedges_extend_neither()
        test_colorbar_drawedges_extend_min()
        test_colorbar_drawedges_extend_max()
        print("\n✓ All tests completed!")
    except Exception as e:
        print(f"\n✗ Error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
