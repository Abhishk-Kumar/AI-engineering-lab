from dotenv import load_dotenv
import os
from groq import Groq

load_dotenv()
# client=Groq(api_key=os.getenv("GROQ_API_KEY"))
client=Groq(api_key=os.environ.get("GROQ_API_KEY"))
model="openai/gpt-oss-120b"


prompt="HI"
prompt2="Explain time travel "
prompt3="Write essay in 1000 words on indian culture"



prompts=[prompt, prompt2, prompt3]



for prompt in prompts:
    message={
    "role": "user",
    "content": prompt}
    messages=[message]
    response=client.chat.completions.create(messages=messages, model=model, temperature=0.7, max_tokens=80)
    usage=response.usage
    print(f"prompt:{prompt} and response : {response.choices[0].message.content}\n prompt tokens: {usage.prompt_tokens} \n complete tokens:{usage.completion_tokens}\n total {usage.total_tokens} finish_reason:{response.choices[0].finish_reason}\n\n")

    


# response=client.chat.completions.create(messages=messages, model=model, temperature=0.7, max_tokens=100)
# print(response.choices[0].message.content)