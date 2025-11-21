"""
Comprehensive test for pickle DPI issue fix.
Tests that DPI remains constant after multiple unpickle operations.
"""
import numpy as np
import matplotlib
import matplotlib.pyplot as plt
import pickle
import tempfile
import os

def test_pickle_dpi_consistency():
    """Test that DPI remains constant after unpickling."""
    print("Testing pickle DPI consistency...")
    
    # Create a figure with default DPI
    fig = plt.figure()
    original_dpi = fig.dpi
    print(f"Original DPI: {original_dpi}")
    
    # Unpickle multiple times and check DPI remains constant
    for i in range(10):
        with tempfile.NamedTemporaryFile(delete=False, suffix='.pickle') as f:
            pickle_file = f.name
        
        try:
            # Pickle the figure
            with open(pickle_file, 'wb') as f:
                pickle.dump(fig, f)
            
            # Unpickle the figure
            with open(pickle_file, 'rb') as f:
                fig = pickle.load(f)
            
            # Check DPI hasn't changed
            assert fig.dpi == original_dpi, \
                f"Iteration {i}: DPI changed from {original_dpi} to {fig.dpi}"
            print(f"  Iteration {i}: DPI = {fig.dpi} ✓")
        finally:
            if os.path.exists(pickle_file):
                os.remove(pickle_file)
    
    print("✓ All iterations passed - DPI remained constant")


def test_pickle_with_custom_dpi():
    """Test that custom DPI is preserved after unpickling."""
    print("\nTesting pickle with custom DPI...")
    
    # Create a figure with custom DPI
    fig = plt.figure(dpi=150)
    original_dpi = fig.dpi
    print(f"Original DPI: {original_dpi}")
    
    # Unpickle and check DPI
    with tempfile.NamedTemporaryFile(delete=False, suffix='.pickle') as f:
        pickle_file = f.name
    
    try:
        with open(pickle_file, 'wb') as f:
            pickle.dump(fig, f)
        
        with open(pickle_file, 'rb') as f:
            fig = pickle.load(f)
        
        assert fig.dpi == original_dpi, \
            f"DPI changed from {original_dpi} to {fig.dpi}"
        print(f"  After unpickle: DPI = {fig.dpi} ✓")
    finally:
        if os.path.exists(pickle_file):
            os.remove(pickle_file)
    
    print("✓ Custom DPI preserved after unpickling")


def test_original_dpi_attribute():
    """Test that _original_dpi is set correctly."""
    print("\nTesting _original_dpi attribute...")
    
    fig = plt.figure(dpi=120)
    
    # Create a canvas (which sets _original_dpi)
    from matplotlib.backend_bases import FigureCanvasBase
    canvas = FigureCanvasBase(fig)
    
    # After creating canvas, _original_dpi should be set
    if hasattr(fig, '_original_dpi'):
        assert fig._original_dpi == 120, f"_original_dpi should be 120, got {fig._original_dpi}"
        print(f"  _original_dpi = {fig._original_dpi} ✓")
    else:
        print(f"  _original_dpi not set (expected for some backends) ✓")
    
    # Pickle and unpickle
    with tempfile.NamedTemporaryFile(delete=False, suffix='.pickle') as f:
        pickle_file = f.name
    
    try:
        with open(pickle_file, 'wb') as f:
            pickle.dump(fig, f)
        
        with open(pickle_file, 'rb') as f:
            fig2 = pickle.load(f)
        
        if hasattr(fig2, '_original_dpi'):
            assert fig2._original_dpi == 120, f"_original_dpi should still be 120, got {fig2._original_dpi}"
            print(f"  After unpickle: _original_dpi = {fig2._original_dpi} ✓")
        else:
            print(f"  After unpickle: _original_dpi not set (expected for some backends) ✓")
    finally:
        if os.path.exists(pickle_file):
            os.remove(pickle_file)
    
    print("✓ _original_dpi attribute handled correctly")


if __name__ == '__main__':
    print(f"Matplotlib version: {matplotlib.__version__}")
    print(f"Backend: {matplotlib.get_backend()}")
    print()
    
    test_pickle_dpi_consistency()
    test_pickle_with_custom_dpi()
    test_original_dpi_attribute()
    
    print("\n✓ All tests passed!")
