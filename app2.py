#Adding user name and age in the link so that it gets added there 

from flask import Flask, request, jsonify
from werkzeug.security import generate_password_hash, check_password_hash  # For password hashing

app = Flask(__name__)

# In-memory user storage (replace with database in real scenario)
users = {}

@app.route('/create_user', methods=['POST'])
def create_user():
    data = request.get_json()

    if not data:
        return jsonify({'message': 'No data provided'}), 400

    username = data.get('username')
    password = data.get('password')
    email = data.get('email')


    if not username or not password or not email:
        return jsonify({'message': 'Missing required fields'}), 400

    if username in users:
        return jsonify({'message': 'Username already exists'}), 400
    
    # Hash the password before storing it
    hashed_password = generate_password_hash(password)

    users[username] = {
        'password': hashed_password,
        'email': email
    }

    return jsonify({'message': 'User created successfully'}), 201


if __name__ == '__main__':
    app.run(debug=True)

'''1. HTTPS Endpoint:
You'll need a secure endpoint (an HTTPS URL) on your server that's designed to handle user creation requests. This endpoint will be responsible for receiving user data and creating the new user account.
2. Request Method:
The endpoint should be able to handle POST requests, as these are commonly used to send data to a server for creating or updating resources.
3. Data Format:
The user data (username, password, email, etc.) will likely be sent as JSON in the request body.
4. Security:
It's crucial to secure the endpoint with appropriate authentication and authorization mechanisms to prevent unauthorized user creation. 
'''
