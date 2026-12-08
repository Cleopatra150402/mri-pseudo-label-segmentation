
from pathlib import Path
import nibabel as nib
import numpy as np
import sys

patient_id = sys.argv[1] if len(sys.argv) > 1 else "P02"

base = Path(r"D:\MRI_data") / patient_id
mask_dir = base / "tumor_segmentation"

if not mask_dir.exists():
    mask_dir = base / "tumor segmentation"

print(f"VALIDATING PATIENT {patient_id}")
print("=" * 50)

if not mask_dir.exists():
    raise FileNotFoundError(f"Mask folder not found: {mask_dir}")

sessions = ["baseline", "fu1", "fu2", "fu3", "fu4"]

for session in sessions:
    image_path = base / "BraTS" / session / "t1c.nii.gz"
    mask_path = mask_dir / f"{patient_id}_tumor_mask_{session}.nii.gz"

    if not image_path.exists() or not mask_path.exists():
        print(f"\n{session}: MRI or mask missing; skipped")
        continue

    image = nib.load(str(image_path))
    mask = nib.load(str(mask_path))

    same_shape = image.shape == mask.shape
    same_affine = np.allclose(
        image.affine, mask.affine, atol=1e-4
    )

    print(f"\nSession: {session}")
    print("Same shape:", same_shape)
    print("Same affine:", same_affine)
    print("Mask labels:", np.unique(np.asarray(mask.dataobj)))
    print("Status:", "PASS" if same_shape and same_affine else "CHECK")
