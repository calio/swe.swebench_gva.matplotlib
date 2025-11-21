"""Test stackplot with cycle references"""
import sys
import os

# Add the lib directory to the path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'lib'))

# Now import matplotlib
import matplotlib
matplotlib.use('Agg')

import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
import numpy

def test_stackplot_with_cycle_references():
    """Test that stackplot works with cycle references like 'C0', 'C1', etc."""
    my_data = numpy.array([[1, 1, 1], [1, 2, 3], [4, 3, 2]])
    fig, ax = plt.subplots()
    ax.plot([1, 3], [1, 3], color='C0')
    ax.add_patch(Rectangle(xy=(1.5, 1.5), width=0.5, height=0.5, facecolor='C1'))
    
    # This should not raise ValueError
    ax.stackplot([1, 2, 3], my_data, colors=['C2', 'C3', 'C4'])
    print("✓ Test passed: stackplot with cycle references works!")

if __name__ == '__main__':
    test_stackplot_with_cycle_references()
