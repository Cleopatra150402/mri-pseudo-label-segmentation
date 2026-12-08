
import nibabel as nib
import numpy as np
from scipy import ndimage
from pathlib import Path

base = Path(r"D:\MRI_data\P01")
mask_dir = base / "tumor segmentation"

sessions = ["baseline", "fu1", "fu2", "fu3", "fu4"]

structure = ndimage.generate_binary_structure(3, 3)

print("LONGITUDINAL TUMOR ANALYSIS")
print("=" * 55)

for session in sessions:
    mask_path = mask_dir / f"P01_tumor_mask_{session}.nii.gz"

    mask = nib.load(str(mask_path))
    data = np.asarray(mask.dataobj)

    binary = data > 0
    components, count = ndimage.label(binary, structure)

    voxel_volume = np.prod(mask.header.get_zooms()[:3])
    sizes = ndimage.sum(
        binary,
        components,
        index=range(1, count + 1)
    )

    print(f"\nSession: {session}")
    print("Connected regions:", count)
    print("Total tumor volume:", round(binary.sum() * voxel_volume, 1), "mm³")

    for i, size in enumerate(sizes, 1):
        print(f"  Region {i}: {int(size)} voxels")
