import os

# Get the current directory path
current_path = os.getcwd()
print(f"--- Scanning: {current_path} ---\n")

# List everything in the folder
entries = os.listdir()

for entry in entries:
    # Check if it's a folder or a file
    if os.path.isdir(entry):
        print(f"[FOLDER] {entry}")
    elif os.path.isfile(entry):
        # Check if it's a Python file
        if entry.endswith(".py"):
            print(f"[PYTHON FILE] 🐍 {entry}")
        else:
            print(f"[FILE] {entry}")

print("\n--- Scan Complete ---")

