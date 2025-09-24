# from flask import Flask, jsonify

# app = Flask(__name__)

# user_list = [
#     {"user_id": 1, "user_name": "stephen Jose", "age": 26},
#     {"user_id": 2, "user_name": "sheeba Jose", "age": 24}
# ]

# @app.route("/hello", methods=['GET'])
# def hello():
#     return jsonify({'message': 'Hello World'})

# @app.route("/user/<int:user_id>", methods=['GET'])
# def user_info(user_id):
#     for x in user_list:
#         if x['user_id'] == user_id:
#             return jsonify({"user_name": x['user_name'], "age": x['age']})
#     return jsonify({'message': 'user not found'})

# @app.route("/user/<string:user_name>/<int:age>", methods=['GET','POST'])
# def add_user(user_name, age):
   
#     new_user_id = user_list[-1]['user_id'] + 1 if user_list else 1

#     new_user = {
#         "user_id": new_user_id,
#         "user_name": user_name,
#         "age": age
#     }
    
#     user_list.append(new_user)
    
#     return jsonify(new_user)


# if __name__ == "__main__":
#     app.run()


from flask import Flask, jsonify

app = Flask(__name__)
user_list = []

@app.route('/add_user/<string:user_name>/<int:age>')
def add_user(user_name, age):
    new_user_id = len(user_list) + 1
    new_user = {
        "user_id": new_user_id,
        "user_name": user_name,
        "age": age
    }

    user_list.append(new_user)
    print("Current user_list:", user_list)
    return jsonify(new_user)
#print(user_list)

if __name__ == "__main__":
    app.run(debug=True)
