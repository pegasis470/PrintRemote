import os
from flask import Flask, abort, redirect, render_template, request,flash, send_from_directory
from utils import get_requests, savefile, ensure_directory_exists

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

@app.route("/admin")
def admin():
    return render_template("admin.html", title="PrintRemote - Admin Dashboard",requests=get_requests())

if __name__ == "__main__":
    app.run(debug=True) 