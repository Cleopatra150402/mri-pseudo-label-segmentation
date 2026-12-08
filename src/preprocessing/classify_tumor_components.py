from pathlib import Path

import nibabel as nib
import numpy as np
from scipy import ndimage

root = Path(r"D:\MRI_data")

def classify_volume(volume):
    if volume < 500:
        return "Small"
    elif volume <= 2000:
        return "Medium"
    return "Large"


for patient_dir in sorted(root.glob("P*")):
    if not patient_dir.is_dir():
        continue

    mask_dir = patient_dir / "tumor_segmentation"

    if not mask_dir.exists():
        mask_dir = patient_dir / "tumor segmentation"

    if not mask_dir.exists():
        continue

    print(f"\nPatient: {patient_dir.name}")
    print("=" * 50)

    for mask_path in sorted(mask_dir.glob("*_tumor_mask_*.nii.gz")):
        nii = nib.load(str(mask_path))
        mask = np.asarray(nii.dataobj)

        voxel_volume = np.prod(nii.header.get_zooms()[:3])

        components, number = ndimage.label(
            mask == 2,
            structure=np.ones((3, 3, 3), dtype=bool)
        )

        sizes = np.bincount(components.ravel())[1:]
        sizes = np.sort(sizes)[::-1]

        session = mask_path.name.split("_mask_")[-1]
        session = session.replace(".nii.gz", "")

        print(f"\nSession: {session}")

        for index, size in enumerate(sizes, start=1):
            volume = size * voxel_volume

            print(
                f"  Component {index}: "
                f"{volume:.1f} mm^3 - "
                f"{classify_volume(volume)}"
            )