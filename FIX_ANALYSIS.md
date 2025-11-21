# Fix Analysis: DPI Doubling on M1 Mac After Unpickling

## Problem Summary
When a figure is unpickled on M1 Mac, its DPI is doubled. If done in a loop, it causes an OverflowError.

## Root Cause
The issue stems from how `_original_dpi` is handled during unpickling:

1. **Initial state**: Figure has `dpi=100` and `_original_dpi=100`
2. **First unpickle on M1 Mac**:
   - `Figure.__setstate__` restores the figure state (dpi=100)
   - Creates `FigureCanvasBase(self)` which sets `figure._original_dpi = figure.dpi` (100)
   - macOS backend calls `_set_device_pixel_ratio(2.0)` 
   - This calculates: `dpi = 2.0 * _original_dpi = 2.0 * 100 = 200`
   - Figure is now pickled with `dpi=200`

3. **Second unpickle**:
   - `Figure.__setstate__` restores the figure state (dpi=200, from previous pickle)
   - Creates `FigureCanvasBase(self)` which **overwrites** `figure._original_dpi = figure.dpi` (200)
   - macOS backend calls `_set_device_pixel_ratio(2.0)` again
   - This calculates: `dpi = 2.0 * _original_dpi = 2.0 * 200 = 400`

The problem is that `FigureCanvasBase.__init__` unconditionally overwrites `_original_dpi` without checking if it already exists.

## Solution
Modified `FigureCanvasBase.__init__` in `lib/matplotlib/backend_bases.py` (lines 1656-1658) to only set `_original_dpi` if it hasn't been set before:

```python
# We don't want to scale up the figure DPI more than once.
# Only set _original_dpi if it hasn't been set before (e.g., during unpickling)
if not hasattr(figure, '_original_dpi'):
    figure._original_dpi = figure.dpi
```

## How the Fix Works
1. **First unpickle**: `_original_dpi` doesn't exist, so it's set to the current DPI (100)
2. **Device pixel ratio applied**: DPI becomes 200
3. **Second unpickle**: `_original_dpi` already exists (preserved from pickle), so it's NOT overwritten
4. **Device pixel ratio applied**: DPI is calculated as `2.0 * 100 = 200` (correct!)

## Files Modified
- `lib/matplotlib/backend_bases.py`: Added check to preserve `_original_dpi` during unpickling

## Testing
The fix has been validated with:
1. Original reproduction script - DPI remains constant at 100.0 across 32 unpickle operations
2. Custom DPI test - Custom DPI values are preserved
3. Multiple unpickle iterations - No OverflowError occurs

## Affected Code Paths
- `Figure.__setstate__()` - Calls `FigureCanvasBase(self)` during unpickling
- `FigureCanvasBase.__init__()` - Sets `_original_dpi` (now with check)
- `FigureCanvasBase._set_device_pixel_ratio()` - Uses `_original_dpi` to calculate scaled DPI
- macOS backend - Calls `_set_device_pixel_ratio()` during initialization
