import zipfile
import os
import shutil

def extract_mangas_to_central_folder(root_dir=".", central_output_folder="extracted_manga"):
    """
    Searches for .cbz files in subdirectories, creates a central output folder if it doesn't exist,
    then for each .cbz file, creates a subdirectory within the central folder named after the parent folder
    (manga title), and extracts the contents of the .cbz file into that subdirectory.

    Args:
        root_dir (str): The root directory to start searching from. Defaults to the current directory.
        central_output_folder (str): The name of the central folder to store all extracted mangas.
    """
    # Create the main central output folder if it doesn't exist
    os.makedirs(central_output_folder, exist_ok=True)
    print(f"Ensured central output directory exists: '{central_output_folder}'")

    for dirpath, dirnames, filenames in os.walk(root_dir):
        # Skip the central output folder itself to avoid infinite loops or processing extracted files
        if os.path.abspath(dirpath).startswith(os.path.abspath(central_output_folder)):
            continue

        for filename in filenames:
            if filename.lower().endswith(".cbz"):
                cbz_filepath = os.path.join(dirpath, filename)
                
                # The name of the manga series is the name of the immediate parent directory of the .cbz file
                manga_series_name = os.path.basename(dirpath)

                # Define the specific output directory for this manga series within the central folder
                # Example: extracted_manga/One Piece
                manga_specific_output_dir = os.path.join(central_output_folder, manga_series_name)

                # Create the specific output directory for this manga series if it doesn't exist
                os.makedirs(manga_specific_output_dir, exist_ok=True)
                # print(f"Ensured directory for '{manga_series_name}' exists: '{manga_specific_output_dir}'")

                # Define the final extraction path for the contents of this specific .cbz file
                # We can extract directly into the manga_specific_output_dir, or create a sub-sub-directory 
                # based on the chapter name. For simplicity and to match your previous request's logic
                # (where chapter name was also used for sub-directory), let's use chapter name.
                # If you prefer to extract all chapters directly into the manga_specific_output_dir, 
                # let me know and I'll adjust this line.
                chapter_name = os.path.splitext(filename)[0]
                final_extraction_path = os.path.join(manga_specific_output_dir, chapter_name)
                
                # Ensure we don't re-extract if the folder already exists and contains files
                if os.path.exists(final_extraction_path) and os.listdir(final_extraction_path):
                    print(f"Skipping extraction for '{filename}': Output directory '{final_extraction_path}' already exists and is not empty.")
                    continue

                os.makedirs(final_extraction_path, exist_ok=True)
                # print(f"Created output directory for chapter: {final_extraction_path}")


                try:
                    with zipfile.ZipFile(cbz_filepath, 'r') as zip_ref:
                        zip_ref.extractall(final_extraction_path)
                    print(f"Successfully extracted '{filename}' to '{final_extraction_path}'.")
                    
                    # Optional: Remove the original .cbz file after successful extraction
                    # os.remove(cbz_filepath)
                    # print(f"Removed original file: {cbz_filepath}")

                except zipfile.BadZipFile:
                    print(f"Error: The file '{cbz_filepath}' is not a valid ZIP file.")
                except Exception as e:
                    print(f"An unexpected error occurred while extracting '{cbz_filepath}': {e}")

# --- How to use the script ---
# Save this code as a .py file (e.g., extract_manga_central.py).
# Place this script in the root directory containing your manga folders.
# Run the script from your terminal using: python extract_manga_central.py

# For demonstration, calling the function with default arguments (current directory and 'extracted_manga' as central folder):
print("Starting manga extraction process...")
extract_mangas_to_central_folder()
print("Manga extraction process finished.")
