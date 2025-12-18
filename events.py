from flask import Blueprint, render_template, request, redirect, session

events_bp = Blueprint("events", __name__)

EVENTS = []

def is_admin():
    return session.get("role") == "admin"


@events_bp.route("/events")
def student_events():
    events = sorted(EVENTS, key=lambda x: x["date"], reverse=True)
    return render_template("events.html", events=events)


@events_bp.route("/admin/events", methods=["GET", "POST"])
def admin_events():
    if not is_admin():
        return redirect("/events")

    if request.method == "POST":
        event_id = request.form.get("event_id")

        if event_id:  # ✏️ EDIT EXISTING EVENT
            for e in EVENTS:
                if e["id"] == int(event_id):
                    e["title"] = request.form["title"]
                    e["description"] = request.form["description"]
                    e["category"] = request.form["category"]
                    e["date"] = request.form["date"]
                    break
        else:  # ➕ ADD NEW EVENT
            EVENTS.append({
                "id": len(EVENTS) + 1,
                "title": request.form["title"],
                "description": request.form["description"],
                "category": request.form["category"],
                "date": request.form["date"]
            })

    return render_template("admin_events.html", events=EVENTS)


@events_bp.route("/admin/events/delete/<int:id>", methods=["POST"])
def delete_event(id):
    global EVENTS
    EVENTS = [e for e in EVENTS if e["id"] != id]
    return redirect("/admin/events")


