from email import encoders
from email.mime.base import MIMEBase
from email.mime.multipart import MIMEMultipart
import os
import smtplib
from email.mime.text import MIMEText
from dotenv import load_dotenv
load_dotenv()

sender_email = os.getenv("SENDER_EMAIL")
sender_password = os.getenv("SENDER_PASSWORD")


def ensure_directory_exists(directory_path = "prints") -> bool:
    """Ensure that the specified directory exists. Create it if it does not exist.
    Args:
        directory_path (str): The path of the directory to check or create.
    """
    if not os.path.exists("Requests.csv"):
        file=open("Requests.csv","w")
        file.write("Name,Email,Filename,FilePath,unique_filename\n")
        file.close()
    else:
        pass
    if not os.path.exists(directory_path):
        os.makedirs(directory_path)
        return True
    else:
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

def send_email(unique_filename: str,status:str) -> None:
    recipient_email = None

    with open("Requests.csv", "r") as file:
        lines = file.readlines()[1:]
        for line in lines:
            name, user_email, fname, fpath, unique_fname = line.strip().split(",")
            if unique_fname == unique_filename:
                recipient_email = user_email
                break

    if not recipient_email:
        return
    if status=="rejected":
        message_body = f"Dear {name}, \nYour print request for {fname} has been rejected. If you have any questions, please contact support.\n\nBest regards,\nPrintRemote Team"
    else:
        message_body = f"Dear {name}, \n\nYour print request for {fname} has been approved, please collect your printed document at your earliest convenience.\n\nBest regards,\nPrintRemote Team"
    message = MIMEMultipart()
    message["Subject"] = f"Print Request {status}"
    message["From"] = sender_email
    message["To"] = recipient_email

    message.attach(MIMEText(message_body, "plain"))


    file_path = os.path.join("prints", unique_filename)
    with open(file_path, "rb") as f:
        part = MIMEBase("application", "octet-stream")
        part.set_payload(f.read())

    encoders.encode_base64(part)
    part.add_header(
        "Content-Disposition",
        f'attachment; filename="{fname}"'
    )

    message.attach(part)

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        server.login(sender_email, sender_password)
        server.sendmail(sender_email, recipient_email, message.as_string())



def approve_request(unique_filename: str) -> None:
    """send a print command to the printer for the specified file.
    Args:
        unique_filename (str): The unique filename of the print request to approve.
    """
    # Implement printer command logic here
    send_email(unique_filename,"approved")
    os.system(f"lp prints/{unique_filename}") 
    os.remove(f"prints/{unique_filename}")
    if not os.path.exists("Requests.csv"):
        return
    lines = []
    with open("Requests.csv", "r") as file:
        lines = file.readlines()
    with open("Requests.csv", "w") as file:
        for line in lines:
            if unique_filename not in line:
                file.write(line)

def reject_request(unique_filename: str) -> None:
    """Reject the specified print request and remove it from the CSV file.

    Args:
        unique_filename (str): The unique filename of the print request to reject.
    """
    send_email(unique_filename,"rejected") 
    if os.path.exists(f"prints/{unique_filename}"):
        os.remove(f"prints/{unique_filename}")
    if not os.path.exists("Requests.csv"):
        return
    lines = []
    with open("Requests.csv", "r") as file:
        lines = file.readlines()
    with open("Requests.csv", "w") as file:
        for line in lines:
            if unique_filename not in line:
                file.write(line)