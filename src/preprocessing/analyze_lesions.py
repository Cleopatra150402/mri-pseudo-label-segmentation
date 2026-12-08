
import nibabel as nib
import numpy as np
from scipy import ndimage

mask_path = (
    r"D:\MRI_data\P01\tumor segmentation"
    r"\P01_tumor_mask_baseline.nii.gz"
)

mask = nib.load(mask_path)
data = np.asarray(mask.dataobj)

# Combine all non-background labels
binary_mask = data > 0

# Find separate 3D connected regions
structure = ndimage.generate_binary_structure(3, 3)
components, number = ndimage.label(
    binary_mask,
    structure=structure
)

voxel_volume = np.prod(mask.header.get_zooms()[:3])

print("CONNECTED LESION ANALYSIS")
print("=" * 45)
print("Number of connected regions:", number)

sizes = ndimage.sum(
    binary_mask,
    components,
    index=range(1, number + 1)
)

for i, size in enumerate(sizes, start=1):
    volume = size * voxel_volume
    print(
        f"Region {i}: "
        f"{int(size)} voxels, "
        f"{volume:.1f} mm³"
    )
