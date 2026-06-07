from flask import Flask, render_template, request, redirect, session
import sqlite3
from questions import questions

app = Flask(__name__)
app.secret_key = "online_exam_secret_key"


# ---------------------------------
# HOME PAGE
# ---------------------------------
@app.route('/')
def home():
    return render_template('index.html')


# ---------------------------------
# LOGIN PAGE
# ---------------------------------
@app.route('/loginpage')
def loginpage():
    return render_template('login.html')


# ---------------------------------
# LOGIN AUTHENTICATION
# ---------------------------------
@app.route('/login', methods=['POST'])
def login():

    email = request.form['email']
    password = request.form['password']

    conn = sqlite3.connect('exam.db')
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM users WHERE email=? AND password=?",
        (email, password)
    )

    user = cursor.fetchone()

    conn.close()

    if user:

        session["name"] = user[1]
        session["email"] = user[2]

        return redirect('/exam')

    return render_template(
        'login.html',
        error="Invalid Email or Password"
    )


# ---------------------------------
# REGISTER PAGE
# ---------------------------------
@app.route('/register', methods=['GET', 'POST'])
def register():

    if request.method == 'POST':

        name = request.form['name']
        email = request.form['email']
        password = request.form['password']

        conn = sqlite3.connect('exam.db')
        cursor = conn.cursor()

        try:

            cursor.execute(
                """
                INSERT INTO users(name,email,password)
                VALUES(?,?,?)
                """,
                (name, email, password)
            )

            conn.commit()
            conn.close()

            return redirect('/loginpage')

        except sqlite3.IntegrityError:

            conn.close()

            return render_template(
                'register.html',
                error="User already exists!"
            )

    return render_template('register.html')


# ---------------------------------
# EXAM PAGE
# ---------------------------------
@app.route('/exam')
def exam():

    if "email" not in session:
        return redirect('/loginpage')

    return render_template(
        'exam.html',
        questions=questions,
        name=session.get("name")
    )


# ---------------------------------
# SUBMIT EXAM
# ---------------------------------
@app.route('/submit_exam', methods=['POST'])
def submit_exam():

    if "email" not in session:
        return redirect('/loginpage')

    score = 0

    total = len(questions)

    for i, q in enumerate(questions, start=1):

        selected_answer = request.form.get(f"q{i}")

        if selected_answer == q["answer"]:
            score += 1

    percentage = round((score / total) * 100, 2)

    if percentage >= 50:
        status = "PASS"
    else:
        status = "FAIL"

    name = session.get("name")
    email = session.get("email")

    conn = sqlite3.connect("exam.db")
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO results
        (name,email,score,total,percentage,status)
        VALUES(?,?,?,?,?,?)
        """,
        (
            name,
            email,
            score,
            total,
            percentage,
            status
        )
    )

    conn.commit()
    conn.close()

    return render_template(
        "result.html",
        score=score,
        total=total,
        percentage=percentage,
        status=status
    )


# ---------------------------------
# RESULT PAGE
# ---------------------------------
@app.route('/result')
def result():

    return redirect('/')


# ---------------------------------
# LOGOUT
# ---------------------------------
@app.route('/logout')
def logout():

    session.clear()

    return redirect('/')


# ---------------------------------
# RUN APPLICATION
# ---------------------------------
if __name__ == '__main__':
    app.run(debug=True)