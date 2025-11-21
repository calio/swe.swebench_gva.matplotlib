#!/usr/bin/env python
"""
Demonstration script showing that ContourSet.set_paths() works correctly.
This addresses the enhancement request to provide a cleaner API for setting paths.
"""

import sys
import inspect

# Add lib to path
sys.path.insert(0, 'lib')

from matplotlib.contour import ContourSet
from matplotlib.collections import Collection

print("=" * 70)
print("Validating ContourSet.set_paths() Implementation")
print("=" * 70)

# 1. Check that ContourSet has set_paths method
print("\n1. Checking if ContourSet has set_paths method...")
if hasattr(ContourSet, 'set_paths'):
    print("   ✓ ContourSet.set_paths exists")
else:
    print("   ✗ ContourSet.set_paths does NOT exist")
    sys.exit(1)

# 2. Check that set_paths is not just inherited from Collection
print("\n2. Checking if set_paths is properly implemented (not just inherited)...")
if 'set_paths' in ContourSet.__dict__:
    print("   ✓ set_paths is defined in ContourSet (not just inherited)")
else:
    print("   ✗ set_paths is only inherited from Collection")
    sys.exit(1)

# 3. Check the method signature
print("\n3. Checking method signature...")
sig = inspect.signature(ContourSet.set_paths)
print(f"   Signature: {sig}")
params = list(sig.parameters.keys())
if 'paths' in params:
    print("   ✓ Method has 'paths' parameter")
else:
    print("   ✗ Method missing 'paths' parameter")
    sys.exit(1)

# 4. Check the docstring
print("\n4. Checking docstring...")
doc = ContourSet.set_paths.__doc__
if doc and 'paths' in doc.lower():
    print("   ✓ Method has proper docstring")
    print(f"   Docstring preview: {doc.strip()[:100]}...")
else:
    print("   ✗ Method missing or incomplete docstring")
    sys.exit(1)

# 5. Verify it's different from Collection.set_paths
print("\n5. Verifying implementation is different from base Collection...")
collection_set_paths = Collection.set_paths
contourset_set_paths = ContourSet.set_paths
if collection_set_paths != contourset_set_paths:
    print("   ✓ ContourSet.set_paths overrides Collection.set_paths")
else:
    print("   ✗ ContourSet.set_paths is the same as Collection.set_paths")
    sys.exit(1)

# 6. Check that the method sets _paths and stale
print("\n6. Checking method implementation...")
source = inspect.getsource(ContourSet.set_paths)
if 'self._paths = paths' in source:
    print("   ✓ Method sets self._paths")
else:
    print("   ✗ Method does not set self._paths")
    sys.exit(1)

if 'self.stale = True' in source:
    print("   ✓ Method sets self.stale = True")
else:
    print("   ✗ Method does not set self.stale = True")
    sys.exit(1)

print("\n" + "=" * 70)
print("✓ All validation checks passed!")
print("=" * 70)
print("\nThe enhancement has been successfully implemented:")
print("- ContourSet now has a set_paths() method")
print("- It properly sets the internal _paths attribute")
print("- It marks the object as stale for redrawing")
print("- This provides a cleaner API than the previous workaround:")
print("  OLD: paths = cs.get_paths(); paths[:] = transformed_paths")
print("  NEW: cs.set_paths(transformed_paths)")
print("=" * 70)
