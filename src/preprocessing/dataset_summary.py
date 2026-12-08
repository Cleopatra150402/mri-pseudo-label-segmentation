
from pathlib import Path
import nibabel as nib
import numpy as np

root = Path(r"D:\MRI_data")

print("DATASET SUMMARY")
print("=" * 60)

for patient_dir in sorted(root.glob("P*")):
    if not patient_dir.is_dir():
        continue

    patient = patient_dir.name
    mask_dir = patient_dir / "tumor_segmentation"

    if not mask_dir.exists():
        mask_dir = patient_dir / "tumor segmentation"

    print(f"\nPatient: {patient}")

    if not mask_dir.exists():
        print("Mask directory not found")
        continue

    for session in ["baseline", "fu1", "fu2", "fu3", "fu4"]:
        image_path = (
            patient_dir / "BraTS" / session / "t1c.nii.gz"
        )
        mask_path = (
            mask_dir / f"{patient}_tumor_mask_{session}.nii.gz"
        )

        if not image_path.exists() or not mask_path.exists():
            continue

        image = nib.load(str(image_path))
        mask = nib.load(str(mask_path))
        labels = np.asarray(mask.dataobj)

        print(
            f"{session}: "
            f"shape={image.shape}, "
            f"labels={np.unique(labels).tolist()}, "
            f"tumor_voxels={int(np.count_nonzero(labels))}, "
            f"shape_match={image.shape == mask.shape}, "
            f"affine_match={np.allclose(image.affine, mask.affine, atol=1e-4)}"
        )
