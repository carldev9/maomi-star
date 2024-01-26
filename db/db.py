from flask import Flask
from flask_pymongo import PyMongo
import os

app = Flask(__name__)

# Use your MongoDB URI
uri = os.getenv('MONGO_URI')
app.config["MONGO_URI"]  = uri
mongo = PyMongo(app)

db = mongo.db


# Now you can use the `mongo` object to interact with your database.