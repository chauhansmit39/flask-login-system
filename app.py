from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = "mysecretkey"

users = {}

@app.route('/')
def login():
    return render_template('login.html')


@app.route('/register')
def register():
    return render_template('register.html')


@app.route('/save_user', methods=['POST'])
def save_user():

    username = request.form['username']
    password = request.form['password']

    users[username] = password

    flash("Registration Successful!")
    return redirect(url_for('login'))


@app.route('/do_login', methods=['POST'])
def do_login():

    username = request.form['username']
    password = request.form['password']

    if username in users and users[username] == password:
        return redirect(url_for('home'))

    flash("Invalid Username or Password")
    return redirect(url_for('login'))

@app.route('/logout')
def logout():
    return redirect(url_for('login'))

@app.route('/home')
def home():
    return render_template('home.html')


if __name__ == "__main__":
    app.run(debug=True)