
import rvt.vis
import rvt.default
import numpy as np
from pathlib import Path
import glob 
from datetime import datetime
import matplotlib.pyplot as plt

#-----------------------------------------------------------------------------------------------------------------------------------
# INPUT in OUTPUT
#-----------------------------------------------------------------------------------------------------------------------------------


input_dir = Path(r"C:\Users\jakad\OneDrive\Desktop\diplomska naloga")
output_dir = Path(r"C:\Users\jakad\OneDrive\Desktop\diplomska naloga\Openness-RVT\output_data")
output_dir.mkdir(parents=True, exist_ok=True)

files = glob.glob('*.tiff',
                  root_dir=input_dir,
                  recursive=True)

files = [f for f in input_dir.rglob('*.tiff') if '.tiff_checkpoint' not in f.name]
print(f'Files: {files}')

#-----------------------------------------------------------------------------------------------------------------------------------
# OPENNESS 
#-----------------------------------------------------------------------------------------------------------------------------------


data_dict = rvt.default.get_raster_arr(str(tif))
arr = np.asarray(data_dict['array'], dtype=np.float32)

if arr.ndim == 3:
    if arr.shape[0] == 1:
        arr = arr[0]
    elif arr.shape[-1] == 1:
            arr = arr[:,:, 0]
    else: 
        arr=arr[0]

dem = arr.astype(np.float32)
        
resolution = data_dict['resolution']
resolution_x = resolution[0]
no_data=np.nan

print(f'arr{dem}')
print(f'arr.ndim= {dem.ndim}')

if dem.ndim != 2:
    raise ValueError(f'Input must be 2D, but got {dem.ndim}')


# ---------------------------------------------------------
# TEST: POSITIVE vs NEGATIVE OPENNESS
# ---------------------------------------------------------

pos_result = rvt.vis.sky_view_factor(
    dem=dem,
    resolution=resolution_x,
    compute_svf=False,
    compute_opns=True,
    compute_asvf=False,
    svf_noise=0,
    svf_n_dir=16,
    svf_r_max=10,
    ve_factor=1,
    no_data=no_data
)

neg_result = rvt.vis.sky_view_factor(
    dem=-dem,
    resolution=resolution_x,
    compute_svf=False,
    compute_opns=True,
    compute_asvf=False,
    svf_noise=0,
    svf_n_dir=16,
    svf_r_max=10,
    ve_factor=1,
    no_data=no_data
)


pos = pos_result['opns']
neg = neg_result['opns']

inverted_greyscale = (np.nanmin(neg) + np.nanmin(neg)) - neg

print('\n--- POSITIVE OPENNESS ---')
print('Min:', np.nanmin(pos))
print('Max:', np.nanmax(pos))
print('Mean:', np.nanmean(pos))

print('\n--- NEGATIVE OPENNESS ---')
print('Min:', np.nanmin(neg))
print('Max:', np.nanmax(neg))
print('Mean:', np.nanmean(neg))

print('\n--- COMPARISON ---')
print('Identical:', np.allclose(pos, neg, equal_nan=True))
print('Mean absolute difference:',
      np.nanmean(np.abs(pos - neg)))

# Visual comparison
fig, axes = plt.subplots(1, 2, figsize=(14, 6))

axes[0].imshow(pos, cmap='gray')
axes[0].set_title('Positive Openness')

axes[1].imshow(neg, cmap='gray_r')
axes[1].set_title('Negative Openness (inverted grayscale)')

plt.tight_layout()
plt.show()
