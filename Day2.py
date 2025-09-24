# Sending data from UI , initially we did only using API how it interact Now we are leaning How from Ui as well we are get posting and deleteing the dat that is being recieved 

from flask import Flask,render_template,request
app = Flask(__name__)

users = [{"user_name":"sheebatjose","user_password":"Stephen123","user_age":26},
         {"user_name":"stephentjose","user_password":"Stephene123","user_age":20}]

@app.route("/login", methods = ['GET','POST'])

def login():
    if request.method == "POST": 
        user_name=request.form.get('user_name')# First when you run the app the get method will run and then when you run type the detils nad then press submit button then post wil be runn
        print(user_name)
    return render_template("login_page.html")


if __name__ == '__main__':
    app.run(debug = True)
    
    
# The Data will be taken from the UI process it and then add to the flask and from flask it will take back to the UI 

