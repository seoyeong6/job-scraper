# BLUEPRINT | DONT EDIT

from flask import Flask, render_template, request
import json

app = Flask("JobScraper")


def load_jobs():
    with open("jobs.json", "r") as f:
        return json.load(f)

# /BLUEPRINT


# 👇🏻 YOUR CODE 👇🏻:

@app.route('/')
def home():
    return render_template("home.html")


@app.route('/search')
def search():
    query = request.args.get("keyword")
    jobs = load_jobs()
    result = []

    for job in jobs:
        if query in job["title"]:
            result.append(job)

    return render_template("search.html", result=result)

# /YOUR CODE


# BLUEPRINT | DONT EDIT

if __name__ == "__main__":
    app.run()

# /BLUEPRINT