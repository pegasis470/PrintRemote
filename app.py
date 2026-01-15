import os
from flask import Flask, abort, redirect, render_template, request,flash, send_from_directory, session, url_for
from utils import get_requests, savefile, ensure_directory_exists,approve_request,reject_request
import dotenv
dotenv.load_dotenv()
ADMIN_USER = "Admin"
ADMIN_PASS = os.getenv("ADMIN_PASS")

app = Flask(__name__)
app.secret_key = "change-this-to-a-long-random-string"
ensure_directory_exists()

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        # Handle form submission logic here
        if request.method == "POST":
            name = request.form.get("name", "").strip()
            email = request.form.get("email", "").strip()
            file = request.files.get("file")


        # Optional: validate extension
        if not file.filename.lower().endswith((".pdf", ".docx")):
            flash("Only PDF or DOCX files are allowed.", "danger")
            return redirect("/")

        # Process / save file here
        savefile(file, name, email)
        flash( "Print request submitted successfully!", "success")
        return redirect("/")
    return render_template("request.html", title="PrintRemote - Request a Print")

@app.route("/prints/<path:filename>")
def serve_file(filename):
    try:
        return send_from_directory("prints", filename, as_attachment=False)
    except FileNotFoundError:
        abort(404)  

@app.route("/files/<path:filename>")
def download_file(filename):
    try:
        return send_from_directory("prints", filename, as_attachment=True)
    except FileNotFoundError:
        abort(404)
@app.route("/approve/<path:filename>")
def approve(filename):
    approve_request(filename)
    return redirect(url_for("admin"))

@app.route("/reject/<path:filename>")
def reject(filename):
    reject_request(filename)
    return redirect(url_for("admin")) 

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        if username == ADMIN_USER and password == ADMIN_PASS:
            session["logged_in"] = True
            return redirect(url_for("admin"))
        else:
            flash("Invalid credentials", "danger")

    return render_template("login.html", title="PrintRemote - Admin Login")
  
@app.route("/admin")
def admin():
    if not session.get("logged_in"):
        return redirect(url_for("login"))

    return render_template(
        "admin.html",
        title="PrintRemote - Admin Dashboard",
        requests=get_requests()
    )

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))

if __name__ == "__main__":
    app.run(debug=True) 