from pyscript import document

def intrams_checker(event=None):

    level = document.querySelector("#level").value
    section = document.querySelector("#section").value

    registration = document.querySelector('input[name="registration"]:checked')
    clearance = document.querySelector('input[name="clearance"]:checked')

    output = document.querySelector("#output")
    image = document.querySelector("#image")

    # Check if answers are selected
    if registration is None or clearance is None:
        output.innerHTML = "<h3>Please answer all the questions.</h3>"
        image.innerHTML = ""
        return

    # If registration or clearance is NO
    if registration.value == "notRegistered" or clearance.value == "notCleared":
        output.innerHTML = "<h3>You cannot join intramurals.</h3>"
        image.innerHTML = ""
        return

    team = ""
    pic = ""

    # Green Hornets
    if (level == "10" or level == "7") and section == "emerald":
        team = "Green Hornets"
        pic = "green hornets.jpg"

    # Yellow Tigers
    elif (level == "10" or level == "7") and section == "ruby":
        team = "Yellow Tigers"
        pic = "yellow tigers.jpg"

    # Red Bulldogs
    elif (level == "9" or level == "8") and section == "emerald":
        team = "Red Bulldogs"
        pic = "red bulldogs.jpg"

    # Blue Bears
    elif (level == "9" or level == "8") and section == "ruby":
        team = "Blue Bears"
        pic = "blue bears.jpg"

    output.innerHTML = f"<h3>You are in the <b>{team}</b> team!</h3>"
    image.innerHTML = f"<img src='{pic}' width='250'>"