import os

def print_directory_contents(directory):
    try:
        # List all entries in the directory
        entries = os.listdir(directory)
        print(f"Contents of '{directory}':")
        
        for entry in entries:
            # Get full path
            full_path = os.path.join(directory, entry)
            # Check if it's a directory or a file
            if os.path.isdir(full_path):
                print(f"[DIR]  {entry}")
            else:
                print(f"[FILE] {entry}")
    except FileNotFoundError:
        print(f"Error: The directory '{directory}' does not exist.")
    except PermissionError:
        print(f"Error: Permission denied to access '{directory}'.")

# Specify the directory you want to print the contents of
directory_to_list = '.'  # Current directory
print_directory_contents(directory_to_list)
