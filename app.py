# import flask and its components.
from flask import *

# import pymysql module - it helps us to create a connection between python flask and mysql
import pymysql
# create a flask application and give it a name.
app = Flask(__name__)


# below is the sign up route.
@app.route("/api/signup", methods = ["POST"])
def signup():
 if request.method == "POST":
  # extract the different details entered on the form.
  username= request.form["username"]
  email= request.form["email"]
  password= request.form["password"]
  phone= request.form["phone"]

  # by use of the print function, lets print all those details sent with the upcoming request.
  # print(username,email,password,phone)

  # establish a connection betweenflask/python and mysql.
  connection = pymysql.connect(host="localhost", user="root", password="", database="sokogardenonline")

  # create a cursor to execute the sql queries.
  cursor = connection.cursor()

  # structure an sql to insert in details received from the form.
  # The %s is a placeholder - A placeholder stands in places of actual values i.e we shall replace it later on.
  sql = "INSERT INTO users(username,email,phone,password) VALUES(%s,%s,%s,%s)"

  # create a tuple that will hold all the data got from the form.
  data=(username,email,password,phone)

  # by use of the cursor execute the sql as you replace the placeholder with actual values.
  cursor.execute(sql, data)

  # commit the changes to the database.
  connection.commit()


  return jsonify({"message":"User registered successfully"})


# run the application.
app.run(debug=True)