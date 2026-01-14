import os

def ensure_directory_exists(directory_path = "prints") -> bool:
    """Ensure that the specified directory exists. Create it if it does not exist.

    Args:
        directory_path (str): The path of the directory to check or create.
    """
    if not os.path.exists(directory_path):
        os.makedirs(directory_path)     
        print(f"Directory created: {directory_path}")
        return True
    else:
        print(f"Directory already exists: {directory_path}")
        return True
    return False

def savefile(file, name: str, email: str, directory_path = "prints") -> str:
    """Save the uploaded file to the specified directory with a unique name.

    Args:
        file: The uploaded file object.
        name (str): The name of the user submitting the file.
        email (str): The email of the user submitting the file.
        directory_path (str): The path of the directory to save the file in.

    Returns:
        str: The path where the file was saved.
    """
    ensure_directory_exists(directory_path)
    filename = file.filename
    unique_filename = f"{name}_{email}_{filename}"
    save_path = os.path.join(directory_path, unique_filename)
    file.save(save_path)
    print(f"File saved to: {save_path}")
    return save_path