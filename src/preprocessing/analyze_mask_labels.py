
import nibabel as nib
import numpy as np

mask_path = (
    r"D:\MRI_data\P01\tumor segmentation"
    r"\P01_tumor_mask_baseline.nii.gz"
)

mask = nib.load(mask_path)
data = np.asarray(mask.dataobj)

voxel_volume_mm3 = np.prod(mask.header.get_zooms()[:3])

print("MASK LABEL ANALYSIS")
print("=" * 40)

for label in np.unique(data):
    count = np.count_nonzero(data == label)
    volume = count * voxel_volume_mm3

    print(
        f"Label {int(label)}: "
        f"{count:,} voxels, "
        f"{volume:,.1f} mm³"
    )

tumor_count = np.count_nonzero(data > 0)

print("\nTotal tumor voxels:", tumor_count)
print(
    "Total tumor volume:",
    f"{tumor_count * voxel_volume_mm3:,.1f} mm³"
)
