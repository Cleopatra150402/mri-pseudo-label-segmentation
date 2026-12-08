from pathlib import Path

import nibabel as nib
import numpy as np
from scipy import ndimage

root = Path(r"D:\MRI_data")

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
        mask = np.asarray(
            nib.load(str(mask_path)).dataobj
        )

        enhancing_mask = mask == 2

        structure = np.ones((3, 3, 3), dtype=bool)

        components, number = ndimage.label(
            enhancing_mask,
            structure=structure
        )

        sizes = np.bincount(components.ravel())[1:]
        sizes = np.sort(sizes)[::-1]

        session = mask_path.name.split("_mask_")[-1]
        session = session.replace(".nii.gz", "")

        print(f"\nSession: {session}")
        print(f"Number of components: {number}")

        for index, size in enumerate(sizes, start=1):
            print(
                f"  Component {index}: "
                f"{size} voxels ({size} mm^3)"
            )