from dotenv import load_dotenv
import os
from groq import Groq
from pydantic import BaseModel
import json

load_dotenv()
# client=Groq(api_key=os.getenv("GROQ_API_KEY"))
client=Groq(api_key=os.environ.get("GROQ_API_KEY"))
model="openai/gpt-oss-120b"


class Ticket(BaseModel):
    name:str
    email:str
    category:str

schema=Ticket.model_json_schema()
text="My name is Abhi and i am from kanpur my email is abhishk001@gmail.com and i m interested to build apps  and my category is tech lets build something amazing together"
prompt=f"this is a customer ticket kindly extract information from this ticket {text}"

messages = [
    {
        "role": "system",
        "content": (
            "You extract structured information from customer tickets. "
            "Return only valid JSON matching this schema:\n"
            f"{json.dumps(schema)}"
        )
    },
    {
        "role": "user",
        "content": text
    }
]

  
respponse=client.chat.completions.create(messages=messages, model=model, temperature=0.7, max_tokens=80, response_format={"type":"json_object"})
print(respponse.choices[0].message.content)








