import os

def ensure_directory_exists(directory_path = "prints") -> bool:
    """Ensure that the specified directory exists. Create it if it does not exist.

    Args:
        directory_path (str): The path of the directory to check or create.
    """
    if not os.path.exists("Users.csv"):
        print("Creating Users.csv file")
        file=open("Users.csv","w") 
        file.write("Name,Email,Password,IsAdmin\n")
        file.close()
    else:
        print("Users.csv file already exists")
        pass    
    
    if not os.path.exists("Requests.csv"):
        print("Creating Requests.csv file")
        file=open("Requests.csv","w") 
        file.write("Name,Email,Filename,FilePath,unique_filename\n")
        file.close()
    else:
        print("Requests.csv file already exists")
        pass
    if not os.path.exists(directory_path):
        os.makedirs(directory_path)
        print(f"Directory created: {directory_path}")
        return True
    else:
        print(f"Directory already exists: {directory_path}")
        return True
    return False

def write_request(name: str, email: str, filename: str,file_path: str, unique_filename: str) -> None:
    file=open("Requests.csv","a") 
    file.write(f"{name},{email},{filename},{file_path},{unique_filename}\n")
    file.close()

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
    filename = file.filename
    unique_filename = f"{name}_{email}_{filename}"
    save_path = os.path.join(directory_path, unique_filename)
    file.save(save_path)
    write_request(name, email, filename, save_path, unique_filename)
    return save_path

def get_requests() -> list:
    """Retrieve all print requests from the CSV file.

    Returns:
        list: A list of dictionaries containing print request details.
    """
    requests = []
    if not os.path.exists("Requests.csv"):
        return requests

    with open("Requests.csv", "r") as file:
        lines = file.readlines()[1:]  # Skip header line
        for line in lines:
            name, email, filename, file_path, unique_filename = line.strip().split(",")
            requests.append({
                "name": name,
                "email": email,
                "filename": filename,
                "file_path": file_path,
                "unique_filename": unique_filename
            })
    return requests     