# 🖨️ PrintRemote

**PrintRemote** is a lightweight internal web service that allows employees to submit print requests remotely while giving administrators full control over what actually gets printed.

All print jobs are:

- Submitted by users over the LAN  
- Queued on the server  
- Reviewed by an admin  
- Printed **only after approval**  
- Notified via email on approval or rejection  

This tool is designed for corporate or office environments to **monitor, control, and reduce printer misuse**.

---

## 🚀 Getting Started

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/pegasis470/PrintRemote
cd PrintRemote
````

---

### 2️⃣ Environment Variables

Create a `.env` file in the project root and add:

```env
SENDER_EMAIL=yourgmail@gmail.com
SENDER_PASSWORD=your_app_password
ADMIN_USER=admin
ADMIN_PASS=admin123
```

> Contact the project author if you don’t have these credentials.

Make sure `.env` is added to `.gitignore`.

---

### 3️⃣ (Optional) Create a Virtual Environment

```bash
python -m venv venv
source venv/bin/activate
```

---

### 4️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 5️⃣ Run the Server

```bash
gunicorn -b your.ip.address:8000 app:app
```

Example:

```bash
gunicorn -b 192.168.29.229:8000 app:app
```

---

### 6️⃣ Access the Application

Open your browser:

* User Portal:

  ```
  http://your.ip.address:8000
  ```

* Admin Dashboard:

  ```
  http://your.ip.address:8000/admin
  ```

Log in using the admin credentials defined in `.env`.

---

## 🔐 Features

* File upload (PDF / DOCX / others)
* Admin approval workflow
* Inline PDF preview
* Download on demand
* Email notifications (Approve / Reject)
* Session-based admin login
* LAN-ready deployment
* Safe file handling with unique filenames
* local storage of request metadata and files to avoid downtime

---

PrintRemote is ideal for offices that want **centralized print control** without expensive enterprise software.
