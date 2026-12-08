from pathlib import Path
import nibabel as nib
import numpy as np

root = Path(r"D:\MRI_data")

labels_info = {
    1: "Necrotic core",
    2: "Enhancing tumor",
    3: "Edema",
}

for patient_dir in sorted(root.glob("P*")):
    if not patient_dir.is_dir():
        continue

    patient = patient_dir.name
    mask_dir = patient_dir / "tumor_segmentation"

    if not mask_dir.exists():
        mask_dir = patient_dir / "tumor segmentation"

    if not mask_dir.exists():
        continue

    print(f"\n{'=' * 55}")
    print(f"Patient: {patient}")
    print("=" * 55)

    for mask_path in sorted(mask_dir.glob("*_tumor_mask_*.nii.gz")):
        mask = np.asarray(nib.load(str(mask_path)).dataobj)
        session = mask_path.stem.replace(
            f"{patient}_tumor_mask_", ""
        ).replace(".nii", "")

        print(f"\nSession: {session}")

        for label, name in labels_info.items():
            voxels = int(np.count_nonzero(mask == label))
            volume = voxels  # voxel size is 1 x 1 x 1 mm

            print(
                f"  Label {label} ({name}): "
                f"{voxels} voxels, {volume} mm^3"
            )