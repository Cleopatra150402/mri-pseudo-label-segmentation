from pathlib import Path
import nibabel as nib

root = Path(r"D:\MRI_data")

for patient_dir in sorted(root.glob("P*")):
    if not patient_dir.is_dir():
        continue

    print(f"\nPatient: {patient_dir.name}")
    print("-" * 50)

    for image_path in sorted(
        (patient_dir / "BraTS").glob("*/t1c.nii.gz")
    ):
        image = nib.load(str(image_path))

        session = image_path.parent.name
        spacing = image.header.get_zooms()[:3]
        voxel_volume = (
            spacing[0] * spacing[1] * spacing[2]
        )

        print(
            f"{session}: "
            f"spacing={spacing}, "
            f"voxel_volume={voxel_volume:.3f} mm^3"
        )