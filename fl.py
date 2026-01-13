from flask import Flask, request, session, redirect, url_for, render_template
app = Flask(__name__)
app.secret_key = "kamalj123"

users = {}

@app.route('/')
def root():
    return render_template('index.html', page='user_reg')

@app.route('/register', methods = ['GET', 'POST'])
def user_reg():
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        if email and password:
            if email in users:  
                return render_template('index.html', page='user_reg', msg="User already registered")
            users[email] = password
            session['email'] = email
            return redirect(url_for('user_log'))
        return render_template('index.html', page='user_reg', msg="Email and password required")
    return render_template('index.html', page='user_reg')

@app.route('/login', methods=['GET', 'POST'])
def user_log():
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        if email in users and users[email] == password:
            session['email'] = email
            return redirect(url_for('user_hom'))
        return render_template('index.html', page='user_log', msg="Invalid credentials")
    return render_template('index.html', page='user_log')

@app.route('/home', methods=['GET'])
def user_hom():
    if session.get('email'):
        return render_template('index.html', page='user_hom',
            msg="Welcome to Flask Authentication System!\n\n"
                "This is a full-stack web application built using Python's Flask framework, implementing secure session-based user authentication.\n\n"
                "The project demonstrates core web development concepts including user registration, login functionality, protected routes, and session management.\n\n"
                "Features:\n"
                "User Registration & Login System\n"
                "Session-based Authentication\n"
                "Password Protection\n"
                "Secure Route Handling\n"
                "Clean & Responsive UI\n\n"
                "Technologies Used: Python (Flask), HTML5, CSS3, Jinja2 Templating\n\n"
                "This project showcases practical implementation of backend logic with Flask, frontend design with HTML/CSS, and smooth integration between user interface and server.")
    return redirect(url_for('user_log'))

@app.route('/logout', methods=['GET'])
def user_logo():
    if session.get('email'):
        session.clear()
    return redirect(url_for('user_log'))

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
