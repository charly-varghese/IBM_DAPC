from pathlib import Path

# Module 01 root directory
root = Path(__file__).resolve().parent / "Module_01_Data_Collection"

print("\n" + "=" * 55)
print(" IBM CAPSTONE - MODULE 01 STRUCTURE AUDIT")
print("=" * 55)

if not root.exists():
    print("\nERROR: Module 01 folder not found!")
    raise SystemExit

# Check Module 01 README
readme = root / "README.md"

print("\nMODULE 01 README CHECK:")
if readme.exists():
    print("README.md: FOUND")
else:
    print("README.md: MISSING")

# Display complete folder structure
print("\nMODULE 01 COMPLETE FILE STRUCTURE:")
print("-" * 55)

for item in sorted(root.rglob("*")):
    relative_path = item.relative_to(root)
    indent = "    " * len(relative_path.parts)

    if item.is_dir():
        print(f"{indent}[FOLDER] {item.name}")
    else:
        print(f"{indent}[FILE]   {item.name}")

# Check five labs
labs = [
    "Lab_01_Review_API_Access",
    "Lab_02_Collecting_Data_Using_APIs",
    "Lab_03_Review_Web_Scraping",
    "Lab_04_Collecting_Data_Using_Web_Scraping",
    "Lab_05_Exploring_the_Dataset",
]

print("\nLAB-WISE STATUS:")
print("-" * 55)

for lab in labs:
    path = root / lab

    if path.exists():
        notebooks = list(path.rglob("*.ipynb"))
        print(f"[FOUND]   {lab}")
        print(f"          Notebooks: {len(notebooks)}")
    else:
        print(f"[MISSING] {lab}")

print("\n" + "=" * 55)
print("MODULE 01 AUDIT COMPLETED")
print("=" * 55)
