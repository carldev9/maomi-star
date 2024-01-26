from flask import Flask
from chat.main import chatbot

app = Flask(__name__) 
app.debug = True

app.register_blueprint(chatbot, url_prefix='/api/chat')

@app.route('/')
def home():
    return "Hello, World!"
  
if __name__ == '__main__': 
   app.run()