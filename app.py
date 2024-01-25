from flask import Flask
from chat.main import send_chat

app = Flask(__name__) 

app.register_blueprint(send_chat, url_prefix='/api/chat')

@app.route('/')
def home():
    return "Hello, World!"
  
if __name__ == '__main__': 
   app.run()