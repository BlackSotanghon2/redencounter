# create a Flask app, tell it what to do when someone visits the homepage,
# and start the server.

# started a server? small flask is a library, big Flask is a tool
from flask import Flask, render_template, request
from match_github import get_topics
from match import match_score

# made a variable called app; Flask(__name__) means name of this current file
app = Flask(__name__)

# I don't know what a decorator is, but it adds instructions to a function
@app.route("/")
def home():
    return render_template("index.html")
# def is the beginnning of a function, return is the end

@app.route("/match", methods=["POST"])
def match():
        user_a = request.form["user_a"]
        user_b = request.form["user_b"]

        topics_a = get_topics(user_a)
        topics_b = get_topics(user_b)

        #added to avoid crashing when a username does not exist or if no starred
        if not topics_a and not topics_b:
             error = "Neither user has any topic data on GitHub."
             return render_template("index.html", error=error)
        elif not topics_a:
             error = f"{user_a} has no topic data on GitHub."
             return render_template("index.html", error=error)
        elif not topics_b:
             error = f"{user_b} has no topic data on GitHub."
             return render_template("index.html", error=error)

        score, shared = match_score(topics_a, topics_b)

        return render_template("results.html",
            user_a=user_a,
            user_b=user_b,
            score=score,
            shared=shared
        )
# __name__ == "__main__": means not to execute if imported
if __name__ == "__main__":
    app.run(debug=True)
# debug=True means server restarts if changes are saved