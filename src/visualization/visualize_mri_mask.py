
import nibabel as nib
import numpy as np
import matplotlib.pyplot as plt

image_path = (
    r"D:\MRI_data\P01\BraTS\baseline\t1c.nii.gz"
)

mask_path = (
    r"D:\MRI_data\P01\tumor segmentation"
    r"\P01_tumor_mask_baseline.nii.gz"
)

image = nib.load(image_path).get_fdata()
mask = nib.load(mask_path).get_fdata()

# Find the axial slice containing the most tumor voxels
tumor_per_slice = np.count_nonzero(mask, axis=(0, 1))
slice_index = int(np.argmax(tumor_per_slice))

image_slice = image[:, :, slice_index]
mask_slice = mask[:, :, slice_index]

plt.figure(figsize=(15, 5))

plt.subplot(1, 3, 1)
plt.imshow(image_slice.T, cmap="gray", origin="lower")
plt.title("T1c MRI")
plt.axis("off")

plt.subplot(1, 3, 2)
plt.imshow(mask_slice.T, cmap="nipy_spectral", origin="lower")
plt.title("Tumor segmentation mask")
plt.axis("off")

plt.subplot(1, 3, 3)
plt.imshow(image_slice.T, cmap="gray", origin="lower")
plt.imshow(
    np.ma.masked_where(mask_slice.T == 0, mask_slice.T),
    cmap="nipy_spectral",
    alpha=0.5,
    origin="lower"
)
plt.title("MRI with tumor overlay")
plt.axis("off")

plt.suptitle(f"P01 baseline — axial slice {slice_index}")
plt.tight_layout()
plt.savefig("results/P01_baseline_visualization.png", dpi=200)
plt.show()
