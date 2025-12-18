from flask import Flask, session, redirect
from events import events_bp

app = Flask(__name__)
app.secret_key = "events-secret"

# Register events module
app.register_blueprint(events_bp)

@app.route("/")
def home():
    return """
    <h2>Events & Announcements Module</h2>
    <a href='/login/admin'>Login as Admin</a><br><br>
    <a href='/login/student'>Login as Student</a>
    """

@app.route("/login/admin")
def login_admin():
    session["role"] = "admin"
    return redirect("/admin/events")

@app.route("/login/student")
def login_student():
    session["role"] = "student"
    return redirect("/events")

@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)
