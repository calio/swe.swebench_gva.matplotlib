"""Test script to reproduce the hexbin mincnt inconsistency issue."""
from matplotlib import pyplot
import numpy as np

np.random.seed(42)

X, Y = np.random.multivariate_normal([0.0, 0.0], [[1.0, 0.1], [0.1, 1.0]], size=250).T
Z = np.ones_like(X)

extent = [-3., 3., -3., 3.]
gridsize = (7, 7)

print("Test 1: no mincnt specified, no C argument")
fig, ax = pyplot.subplots(1, 1)
result1 = ax.hexbin(
    X, Y,
    extent=extent,
    gridsize=gridsize,
    linewidth=0.0,
    cmap='Blues',
)
ax.set_facecolor("green")
# Count non-NaN values in the result
count1 = np.sum(~np.isnan(result1.get_array()))
print(f"  Non-NaN hexbins: {count1}")
pyplot.close(fig)

print("\nTest 2: mincnt=1 specified, no C argument")
fig, ax = pyplot.subplots(1, 1)
result2 = ax.hexbin(
    X, Y,
    mincnt=1,
    extent=extent,
    gridsize=gridsize,
    linewidth=0.0,
    cmap='Blues',
)
ax.set_facecolor("green")
count2 = np.sum(~np.isnan(result2.get_array()))
print(f"  Non-NaN hexbins: {count2}")
pyplot.close(fig)

print("\nTest 3: no mincnt specified, C argument specified")
fig, ax = pyplot.subplots(1, 1)
result3 = ax.hexbin(
    X, Y,
    C=Z,
    reduce_C_function=np.sum,
    extent=extent,
    gridsize=gridsize,
    linewidth=0.0,
    cmap='Blues',
)
ax.set_facecolor("green")
count3 = np.sum(~np.isnan(result3.get_array()))
print(f"  Non-NaN hexbins: {count3}")
pyplot.close(fig)

print("\nTest 4: mincnt=1 specified, C argument specified")
fig, ax = pyplot.subplots(1, 1)
result4 = ax.hexbin(
    X, Y,
    C=Z,
    reduce_C_function=np.sum,
    mincnt=1,
    extent=extent,
    gridsize=gridsize,
    linewidth=0.0,
    cmap='Blues',
)
ax.set_facecolor("green")
count4 = np.sum(~np.isnan(result4.get_array()))
print(f"  Non-NaN hexbins: {count4}")
pyplot.close(fig)

print("\nTest 5: mincnt=0 specified, C argument specified")
fig, ax = pyplot.subplots(1, 1)
result5 = ax.hexbin(
    X, Y,
    C=Z,
    reduce_C_function=np.sum,
    mincnt=0,
    extent=extent,
    gridsize=gridsize,
    linewidth=0.0,
    cmap='Blues',
)
ax.set_facecolor("green")
count5 = np.sum(~np.isnan(result5.get_array()))
print(f"  Non-NaN hexbins: {count5}")
pyplot.close(fig)

print("\n" + "="*60)
print("ANALYSIS:")
print("="*60)
print(f"Test 2 (mincnt=1, no C): {count2} hexbins")
print(f"Test 4 (mincnt=1, with C): {count4} hexbins")
print(f"Expected: Both should show the same number of hexbins")
print(f"Actual: Test 4 shows fewer hexbins than Test 2")
print(f"Difference: {count2 - count4} fewer hexbins in Test 4")
print("\nThis confirms the bug: mincnt=1 with C shows gridpoints with >= 2 data points")
print("instead of >= 1 data points like the no-C case.")
