from flask import Flask, redirect, render_template, request,flash
from utils import savefile, ensure_directory_exists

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

if __name__ == "__main__":
    app.run(debug=True) 