from flask import Flask
from flask_pymongo import PyMongo
import os

app = Flask(__name__)

# Use your MongoDB URI
uri = os.getenv('MONGO_URI')
mongodb_client = PyMongo(app, uri=uri)

db = mongodb_client.db


# Now you can use the `mongo` object to interact with your database.