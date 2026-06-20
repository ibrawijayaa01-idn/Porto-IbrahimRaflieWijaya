import os

from flask import Flask, render_template


app = Flask(__name__, template_folder="pages", static_folder="static")


NAV_ITEMS = [
    ("Home", "index"),
    ("About", "about"),
    ("Education", "education"),
    ("Experience", "experience"),
    ("Projects", "projects"),
    ("Course", "course"),
    ("Skills", "skills"),
    ("Certifications", "certifications"),
    ("Achievements", "achievements"),
    ("Gallery", "gallery"),
    ("Resume", "resume"),
    ("Contact", "contact"),
]


PAGE_TITLES = {
    "index": "Home",
    "about": "About Me",
    "education": "Education",
    "experience": "Experience",
    "projects": "Projects",
    "course": "Course & Training",
    "skills": "Skills",
    "certifications": "Certifications",
    "achievements": "Achievements",
    "gallery": "Gallery",
    "resume": "Resume",
    "contact": "Contact",
}


@app.context_processor
def inject_navigation():
    return {"nav_items": NAV_ITEMS}


@app.route("/")
def index():
    return render_template("index.html", title=PAGE_TITLES["index"], active_page="index")


def render_page(page_name):
    return render_template(f"{page_name}.html", title=PAGE_TITLES[page_name], active_page=page_name)


for page in PAGE_TITLES:
    if page == "index":
        continue
    app.add_url_rule(f"/{page}", endpoint=page, view_func=lambda page=page: render_page(page))


if __name__ == "__main__":
    app.run(debug=os.environ.get("FLASK_DEBUG", "0") == "1")
