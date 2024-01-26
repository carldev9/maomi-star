from bson.json_util import dumps, loads
from dotenv import load_dotenv
from flask import Blueprint, jsonify
from openai import OpenAI
from db.db import db
import os
import json
from pprint import pprint


load_dotenv()

chatbot = Blueprint('chatbot', __name__)

openai_key = os.getenv('OPENAI_KEY')
org_ID = "org-r9NOE1o3lambC6W9LhSlfw1f"
client = OpenAI(
  organization= org_ID,
  api_key = openai_key
)

message_array = []
target_language = "Traditional chinese"
instruction_language = "English"
system_content = "You are a storyteller. Based on the interests of the user, whom you can assume to be around 7-10 years old, you will provide stories in "+target_language+" up to 100 words long.  After telling the story, you can ask the child if he/she is interested to learn the top 5 vocabulary used in the story. If yes, \
then provide the vocabulary and the "+target_language+" and "+instruction_language+" meaning.  Introduce them one by one.  Check if the child is ready to continue before introducing the next one. provide the story in "+target_language+" but your instructions in "+instruction_language+".  Do not provide any phonetic information (such as pinyin or jyutping) in your text.  Do not provide any responses which are inappropriate for children under 12.  Provide your responses in Markdown.  If you are asking the child a forced choice question (such as Yes or No), please provide buttons in markdown but always provide final choice which is \"I don't know\" "

@chatbot.route('/send_classic_fables', methods=['GET'])
def classic_fables():
    # You can return a response here. For example:
    collection = db.GPT_learningmodules.find_one({'label': 'Classic Fables'})
    data = json.loads(dumps(collection))
    if data:
        return jsonify(data['units'][0])
    else:
        return jsonify({'message': 'No data found'})
    # print(learningmodules)
    # button_content = "Three Little Pigs"
    # button_template = "Please tell me a story about "+button_content+". "
    # message_array.append({"role":"system", "content":system_content})
    # message_array.append({"role": "user", "content": button_template})
    
    # while True:
    #   completion = client.chat.completions.create(
    #     model="gpt-4-1106-preview",
    #     messages=message_array,
    #     stream=False
    #   )
    #   assistant_response = completion.choices[0].message.content
    #   print(assistant_response)

    #   message_array.append({"role":"assistant", "content": assistant_response})

    #   user_response = input("Your Answer:")
    #   if user_response == "end":
    #     break
    #   else:
    #     message_array.append({"role":"assistant", "content": user_response})
    # pprint(message_array)