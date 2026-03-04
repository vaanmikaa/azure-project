from flask import Flask, render_template, request, redirect
import pyodbc

app = Flask(__name__)

# Database connection
conn = pyodbc.connect(
    'DRIVER={ODBC Driver 17 for SQL Server};'
    'SERVER=mywebappserver12345.database.windows.net;'
    'DATABASE=mydatabase;'
    'UID=your_username;'
    'PWD=your_password'
)
cursor = conn.cursor()


@app.route('/')
def home():
    return render_template('index.html')


# ✅ ADD THIS ROUTE
@app.route('/add', methods=['POST'])
def add_user():
    name = request.form['name']
    cursor.execute("INSERT INTO Students (Name) VALUES (?)", name)
    conn.commit()
    return redirect('/users')


@app.route('/users')
def users():
    cursor.execute("SELECT * FROM Students")
    data = cursor.fetchall()
    return str(data)


if __name__ == '__main__':
    app.run()
