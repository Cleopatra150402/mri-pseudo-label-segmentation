
from pathlib import Path
import nibabel as nib
import numpy as np

image_path = Path(
    r"D:\MRI_data\P01\BraTS\baseline\t1c.nii.gz"
)

mask_path = Path(
    r"D:\MRI_data\P01\tumor segmentation\P01_tumor_mask_baseline.nii.gz"
)

print("MRI AND MASK VALIDATION")
print("=" * 50)

if not image_path.exists() or not mask_path.exists():
    raise FileNotFoundError("MRI image or tumor mask was not found.")

image = nib.load(str(image_path))
mask = nib.load(str(mask_path))

image_data = image.get_fdata()
mask_data = mask.get_fdata()

print("\nMRI image:")
print("Shape:", image.shape)
print("Voxel spacing:", image.header.get_zooms())
print("Data type:", image.get_data_dtype())

print("\nTumor mask:")
print("Shape:", mask.shape)
print("Voxel spacing:", mask.header.get_zooms())
print("Data type:", mask.get_data_dtype())
print("Unique label values:", np.unique(mask_data))

print("\nSpatial compatibility:")
print("Same shape:", image.shape == mask.shape)
print(
    "Same affine:",
    np.allclose(image.affine, mask.affine, atol=1e-4)
)

print("\nTumor voxel count:", np.count_nonzero(mask_data))
print("Background voxel count:", np.count_nonzero(mask_data == 0))

if image.shape == mask.shape and np.allclose(
    image.affine, mask.affine, atol=1e-4
):
    print("\nRESULT: MRI and mask are spatially compatible.")
else:
    print("\nRESULT: MRI and mask need further alignment checks.")
