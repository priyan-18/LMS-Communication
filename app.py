from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Dummy login credentials
username = "student"
password = "kare123"

# Dummy timetable data with free periods for multiple staff members
timetable_data = {
    "Staff1": [
        ["Math", "Science", "Free", "English", "Free"],
        ["Math", "Free", "History", "Science", "Free"],
        ["Free", "English", "Math", "Free", "History"]
    ],
    "Staff2": [
        ["Free", "Science", "Math", "Free", "English"],
        ["Free", "Math", "Free", "Science", "History"],
        ["Math", "Free", "Science", "English", "Free"]
    ],
    "Staff3": [
        ["History", "Free", "Math", "Science", "Free"],
        ["Science", "Math", "Free", "English", "Free"],
        ["Free", "History", "Math", "Free", "Science"]
    ],
    "Staff4": [
        ["Math", "Free", "Science", "History", "Free"],
        ["Free", "English", "Math", "Science", "History"],
        ["Science", "Free", "English", "Free", "Math"]
    ]
}

@app.route('/')
def login():
    return render_template('login.html')

@app.route('/login', methods=['POST'])
def do_login():
    entered_username = request.form['username']
    entered_password = request.form['password']
    if entered_username == username and entered_password == password:
        return redirect(url_for('select_staff'))
    else:
        return "Invalid username or password."

@app.route('/select_staff')
def select_staff():
    return render_template('select_staff.html', staff_data=timetable_data.keys())

@app.route('/timetable/<staff_name>')
def timetable(staff_name):
    staff_timetable = timetable_data.get(staff_name)
    if not staff_timetable:
        return "Staff not found", 404
    return render_template('timetable.html', staff_name=staff_name, timetable=staff_timetable)

@app.route('/message/<staff_name>/<int:period>/<int:day>', methods=['GET', 'POST'])
def send_message(staff_name, period, day):
    if request.method == 'POST':
        message = request.form['message']
        # Process the message (e.g., store or send it)
        return f"Message sent to {staff_name} for period {period + 1} on day {day + 1}: {message}"
    return render_template('message.html', staff_name=staff_name, period=period, day=day)

if __name__ == '__main__':
    app.run(debug=True)
