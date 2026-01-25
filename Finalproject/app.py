# I asked ChatGPT how to append data to a list
# I asked ChatGPT how to reference session data across routes
# I asked ChatGPT what the difference between redirecting and render_templates
# I asked ChatGPT what does let do and what does const mean

from flask import Flask,redirect, render_template, request, url_for, session

app = Flask(__name__)
app.secret_key = "dev"

# STATUS: CHECKED BUT YOU NEED TO FINISH THE HTML INPUT WIDTH AND HANDELING THE WORKSHEETS TRANSITION TO DISPLAY ON WORK.HTML
@app.route("/", methods=["GET", "POST"])
def index():
    # Show the main page which allows the user to input their desired work and rest times 
    if request.method == "POST":
        
        # Makes sure that the timers and pomodoros have been set
        workm = request.form.get("workm")
        if not workm:
            return redirect("/")
        
        restm = request.form.get("restm")
        if not restm:
            return redirect("/")
        
        pomodoros = request.form.get("pomodoros")
        if not pomodoros:
            return redirect("/")
        
        # This makes the data inputed accessible throughout all my routes
        workm = int(request.form.get("workm"))
        restm = int(request.form.get("restm"))
        pomodoros = int(request.form.get("pomodoros"))

        session["workm"] = int(workm)
        session["restm"] = int(restm)
        session["pomodoros"] = int(pomodoros)
        session["current"] = 1
        # If everything works, it goes to work
        return redirect(url_for("work"))

    # SHOWS the index page
    return render_template("index.html")

# STATUS: NOT DONE
@app.route("/work", methods=["GET", "POST"])
def work():
    # Shows the time inputed for the work period of the pomodoro
    workm = session.get("workm")
    current = session.get("current")
    total = session.get("pomodoros")

    # SAFETY CHECK DONT TOUCH
    if not workm or not total:
        return redirect(url_for("index"))
    
    return render_template("work.html", workm=workm, current=current, total=total)

# STATUS: NOT DONE
@app.route("/rest")
def rest():
    # Shows once in the rest period of the pomodoro
    restm = session.get("restm")
    current = session.get("current")
    total = session.get("pomodoros")

    # SAFTEY CHECK DO NOT TOUCH
    if not restm or not total:
        return redirect(url_for("index"))
    
    # Pomodoro counter
    display_current = current
    session["current"] = current + 1

    if session["current"] > total:
        return redirect(url_for("finished"))

    return render_template("rest.html", restm=restm, current=display_current, total=total)



# STATUS: NOT DONE
@app.route("/finished")
def finished():
    # Shows a congratulatory message once the pomodoro(s) are complete
    
    session.clear()
    return render_template("finished")


if __name__ == "__main__":
    app.run(debug=True)