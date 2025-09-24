from flask import Flask, jsonify # from object flask import Flask class

app = Flask(__name__) # creating an object of flask -- what module we are using then we should create that object then from this object we can other things that are required for that app 

@app.route("/route", methods = ['GET'])# before the slash the systems ip address will be there  
def hello():
    return jsonify({'message':'Hello word!'}) #This route returns the messages in the website 

# To run the app 

if __name__ == "__main__": # it will create a server in background and run in the background
    app.run()