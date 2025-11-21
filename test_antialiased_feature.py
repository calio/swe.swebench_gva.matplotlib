#!/usr/bin/env python
"""
Test script to verify the new get_antialiased/set_antialiased methods on Text objects.
"""

import sys
sys.path.insert(0, 'lib')

import matplotlib as mpl
from matplotlib.text import Text, Annotation

def test_text_antialiased():
    """Test get_antialiased and set_antialiased methods on Text objects."""
    
    print("Testing Text.get_antialiased() and Text.set_antialiased()...")
    
    # Test 1: Default behavior (should use rcParams)
    text = Text(0.5, 0.5, "test")
    default_aa = mpl.rcParams['text.antialiased']
    assert text.get_antialiased() == default_aa, \
        f"Expected {default_aa}, got {text.get_antialiased()}"
    print(f"✓ Test 1 passed: Default antialiased = {default_aa}")
    
    # Test 2: Set to True
    text.set_antialiased(True)
    assert text.get_antialiased() is True, \
        f"Expected True, got {text.get_antialiased()}"
    print("✓ Test 2 passed: set_antialiased(True) works")
    
    # Test 3: Set to False
    text.set_antialiased(False)
    assert text.get_antialiased() is False, \
        f"Expected False, got {text.get_antialiased()}"
    print("✓ Test 3 passed: set_antialiased(False) works")
    
    # Test 4: Set to None (should use rcParams)
    text.set_antialiased(None)
    assert text.get_antialiased() == default_aa, \
        f"Expected {default_aa}, got {text.get_antialiased()}"
    print(f"✓ Test 4 passed: set_antialiased(None) uses rcParams")
    
    # Test 5: Stale flag is set when antialiased changes
    text.set_antialiased(True)
    text.stale = False
    text.set_antialiased(False)
    assert text.stale is True, "Expected stale flag to be True"
    print("✓ Test 5 passed: stale flag is set when antialiased changes")
    
    # Test 6: Stale flag is not set when antialiased doesn't change
    text.set_antialiased(False)
    text.stale = False
    text.set_antialiased(False)
    assert text.stale is False, "Expected stale flag to be False"
    print("✓ Test 6 passed: stale flag is not set when antialiased doesn't change")


def test_annotation_antialiased():
    """Test that Annotation inherits antialiased methods from Text."""
    
    print("\nTesting Annotation.get_antialiased() and Annotation.set_antialiased()...")
    
    # Test 1: Default behavior
    ann = Annotation("test", xy=(0.5, 0.5))
    default_aa = mpl.rcParams['text.antialiased']
    assert ann.get_antialiased() == default_aa, \
        f"Expected {default_aa}, got {ann.get_antialiased()}"
    print(f"✓ Test 1 passed: Annotation default antialiased = {default_aa}")
    
    # Test 2: Set to True
    ann.set_antialiased(True)
    assert ann.get_antialiased() is True, \
        f"Expected True, got {ann.get_antialiased()}"
    print("✓ Test 2 passed: Annotation.set_antialiased(True) works")
    
    # Test 3: Set to False
    ann.set_antialiased(False)
    assert ann.get_antialiased() is False, \
        f"Expected False, got {ann.get_antialiased()}"
    print("✓ Test 3 passed: Annotation.set_antialiased(False) works")


if __name__ == "__main__":
    try:
        test_text_antialiased()
        test_annotation_antialiased()
        print("\n✅ All tests passed!")
    except AssertionError as e:
        print(f"\n❌ Test failed: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
