
from pathlib import Path

DATA_DIR = Path(r"D:\nnUNet_raw")

def inspect_dataset():
    print("MRI DATASET INSPECTION")
    print("=" * 40)
    print(f"Dataset directory: {DATA_DIR}")

    if not DATA_DIR.exists():
        print("Dataset directory does not exist.")
        return

    files = list(DATA_DIR.rglob("*"))

    image_files = [
        f for f in files
        if f.is_file() and (
            f.name.endswith(".nii.gz")
            or f.name.endswith(".nii")
        )
    ]

    print(f"\nTotal files found: {len(files)}")
    print(f"MRI/NIfTI files found: {len(image_files)}")

    for file in image_files[:20]:
        print(file)

    if not image_files:
        print("\nNo MRI files found yet.")
        print("This is normal if the dataset has not been downloaded.")

if __name__ == "__main__":
    inspect_dataset()
