from flask import Flask, request, session

app = Flask(__name__)
app.secret_key = "kamalj123"

users = []

@app.route('/register', methods = ['POST'])
def user_reg():
    email = request.form.get('email')
    contact_number = request.form.get('contact_number')
    if email:
         session['email'] = email
         users.append(email)
    if contact_number:
        session['contact_number'] = contact_number
        users.append(contact_number)
    if email or contact_number:
        return f"user registered {email or contact_number}"
    return "email or contact_number required"

@app.route('/login', methods=['POST'])
def user_log():
    email = request.form.get('email')
    contact_number = request.form.get('contact_number')

    if session.get('email') and email == session.get('email'):
        return f"user logged in {email}"
    if session.get('contact_number') and contact_number == session.get('contact_number'):
        return f"user logged in {contact_number}"
    return "user not registered"

@app.route('/home', methods=['GET'])
def user_hom():
    email = request.args.get('email')
    contact_number = request.args.get('contact_number')

    if session.get('email') and email == session.get('email'):
        return f"Welcome user {email}"
    if session.get('contact_number') and contact_number == session.get('contact_number'):
        return f"Welcome user {contact_number}"
    return "user needs to login"

@app.route('/logout', methods=['GET'])
def user_logo():
    email = request.args.get('email')
    contact_number = request.args.get('contact_number')

    if session.get('email') and session.get('email') == email:
        session.clear()
        return f"user logged out {email}"
    if session.get('contact_number') and session.get('contact_number') == contact_number:
        session.clear()
        return f"user logged out {contact_number}"
    return "user not logged in"

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
