from flask import Flask, render_template, request, redirect, url_for, session
import sqlite3

app = Flask(__name__)
app.secret_key = 'supersecretkey'

def init_db():
    conn = sqlite3.connect('students.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS students
                 (roll TEXT PRIMARY KEY, 
                  name TEXT, 
                  attendance TEXT, 
                  fees TEXT, 
                  timetable TEXT, 
                  marks TEXT)''')  # COMMA HATA DIYA
    conn.commit()
    conn.close()

init_db()

@app.route('/')
def home():
    return redirect(url_for('register'))

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        roll = request.form['roll']
        name = request.form['name']
        attendance = request.form['attendance']
        fees = request.form['fees']
        timetable = request.form['timetable']
        marks = request.form['marks']
        conn = sqlite3.connect('students.db')
        c = conn.cursor()
        try:
            c.execute("INSERT INTO students VALUES (?,?,?,?,?,?)",
                      (roll, name, attendance, fees, timetable, marks))
            conn.commit()
            conn.close()
            return redirect(url_for('login'))
        except:
            conn.close()
            return 'Roll already exists <a href="/register">Back</a>'
    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        roll = request.form['roll']
        conn = sqlite3.connect('students.db')
        c = conn.cursor()
        c.execute("SELECT * FROM students WHERE roll=?", (roll,))
        student = c.fetchone()
        conn.close()
        if student:
            session['roll'] = roll
            return redirect(url_for('chat'))
        else:
            return 'Invalid Roll <a href="/login">Back</a>'
    return render_template('login.html')

@app.route('/chat')
def chat():
    if 'roll' not in session:
        return redirect(url_for('login'))
    return render_template('chat.html')

@app.route('/ask', methods=['POST'])
def ask():
    if 'roll' not in session:
        return redirect(url_for('login'))
    
    question = request.form['question']
    conn = sqlite3.connect('students.db')
    c = conn.cursor()
    c.execute("SELECT * FROM students WHERE roll=?", (session['roll'],))
    student = c.fetchone()
    conn.close()
    
    if question == 'attendance':
        return f"<b>Attendance:</b> {student[2]}%"
    elif question == 'fees':
        return f"<b>Fees Status:</b> {student[3]}"
    elif question == 'timetable':
        return f"<b>Timetable:</b> {student[4]}"
    elif question == 'marks':
        return f"<b>Marks:</b> {student[5]}%"
    else:
        return "Sorry, samjha nahi"

if __name__ == '__main__':
    app.run(debug=True)
