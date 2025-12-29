from flask import Flask, render_template, request, session, redirect, url_for

app = Flask(__name__)
app.secret_key = "codsoft_secret_key"

@app.route("/", methods=["GET", "POST"])
def calculator():
    if "history" not in session:
        session["history"] = []

    result = ""
    if request.method == "POST":
        expression = request.form.get("expression", "")
        try:
            result = str(eval(expression))
            session["history"].append(f"{expression} = {result}")
            session.modified = True
        except:
            result = "Error!"
        return render_template("index.html", result=result, history=session["history"], expression="")

    return render_template("index.html", result=result, history=session["history"], expression="")

@app.route("/clear_history")
def clear_history():
    session["history"] = []
    return redirect(url_for("calculator"))

if __name__ == "__main__":
    app.run(debug=True)
