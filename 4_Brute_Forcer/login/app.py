from flask import Flask, request, jsonify

app = Flask(__name__)

USER_CREDENTIALS = {
    "username": "admin",
    "password": "pass"
}

@app.route('/login', methods=['POST'])
def login():
    if request.content_type != 'application/json':
        return jsonify({"message": "Content-type must be application/json"}), 415
    
    data = request.json
    username = data.get('username')
    password = data.get('password')

    if username == USER_CREDENTIALS['username'] and password == USER_CREDENTIALS['password']:
        return jsonify({"message": "Login successful!"}), 200
    else:
        return jsonify({"message": "Invalid credentials"}), 401

if __name__ == '__main__':
    app.run(debug=True)
