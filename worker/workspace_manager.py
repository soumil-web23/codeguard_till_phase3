import zipfile
import os

def unzip_source(job_uuid: str) -> None:
    """
    Unzips the source code for a given job into a dedicated workspace.
    
    Args:
        job_uuid (str): The unique identifier for the job.
        
    Raises:
        Exception: If a Zip Slip vulnerability is detected.
        FileNotFoundError: If the source zip file does not exist.
    """
    # Define base paths - assuming relative to the run location (root)
    # Intern B code used ".", we keep it consistent with our storage layout
    base_path = os.path.join("storage", job_uuid)
    source_zip = os.path.join(base_path, "source.zip")
    target_dir = os.path.join(base_path, "code")

    # Create the target directory if it doesn't exist
    if not os.path.exists(target_dir):
        os.makedirs(target_dir, exist_ok=True)
        print(f"Created directory: {target_dir}")

    # Check if source zip exists
    if not os.path.exists(source_zip):
        raise FileNotFoundError(f"Source file not found at: {source_zip}")

    print(f"Extracting {source_zip} to {target_dir}...")

    with zipfile.ZipFile(source_zip, 'r') as zf:
        # Get the absolute path of the target directory for security check
        target_dir_abs = os.path.abspath(target_dir)
        
        for member in zf.namelist():
            # Construct the full path of the file to be extracted
            member_path = os.path.join(target_dir, member)
            member_path_abs = os.path.abspath(member_path)

            # Zip Slip Prevention:
            # Ensure the resolved path starts with the intended target directory path
            if not member_path_abs.startswith(target_dir_abs):
                raise Exception(f"Security Alert: Zip Slip vulnerability detected! File '{member}' attempts to write outside the target directory.")

            # If safe, extract the file
            # Note: We extract individually to maintain control over the process
            zf.extract(member, target_dir)
            
    print("Extraction complete.")
