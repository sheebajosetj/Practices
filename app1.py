from flask import Flask, jsonify

app = Flask(__name__)

user_list = [ # taking list of dictionary
    {"user_id":1,"user_name":"stephen Jose","age": 26},
    {"user_id":2,"user_name":"sheeba Jose","age": 24}
]
# No both function can have same name 
@app.route("/hello", methods = ['GET'])
def hello():
    return jsonify({'message':'Hello World'})

@app.route("/user/<int:user_id>", methods = ['GET'])
def user_info(user_id):
    for x in user_list: #iterating through list x will be first user_id
        if(x['user_id']==user_id):
            return jsonify({"user_name":x['user_name'],"age":x['age']}) # Dictionary 
    return jsonify({'message':'user not found'}) # outside for loop where the condition if not found in the if condidtion it stops and returns the return message
#jsonify is a helper function used to convert Python data (like dictionaries or lists) into JSON format and return it as a proper HTTP response.


# add user

if __name__ == "__main__":
    app.run()