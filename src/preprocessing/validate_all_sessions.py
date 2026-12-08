
from pathlib import Path
import nibabel as nib
import numpy as np

base = Path(r"D:\MRI_data\P01")
mask_dir = base / "tumor segmentation"
sessions = ["baseline", "fu1", "fu2", "fu3", "fu4"]

print("MRI-MASK SPATIAL VALIDATION")
print("=" * 55)

for session in sessions:
    image_path = base / "BraTS" / session / "t1c.nii.gz"
    mask_path = mask_dir / f"P01_tumor_mask_{session}.nii.gz"

    print(f"\nSession: {session}")

    if not image_path.exists() or not mask_path.exists():
        print("ERROR: MRI or mask missing")
        continue

    image = nib.load(str(image_path))
    mask = nib.load(str(mask_path))

    same_shape = image.shape == mask.shape
    same_affine = np.allclose(
        image.affine, mask.affine, atol=1e-4
    )

    print("MRI shape:", image.shape)
    print("Mask shape:", mask.shape)
    print("Same shape:", same_shape)
    print("Same affine:", same_affine)
    print("Mask labels:", np.unique(np.asarray(mask.dataobj)))

    if same_shape and same_affine:
        print("STATUS: PASS")
    else:
        print("STATUS: NEEDS INVESTIGATION")
