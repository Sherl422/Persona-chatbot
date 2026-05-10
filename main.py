from dotenv import load_dotenv
load_dotenv()

from langchain_mistralai import ChatMistralAI, MistralAIEmbeddings
from langchain.chat_models import init_chat_model
from langchain.messages import AIMessage, HumanMessage, SystemMessage

import json
#Chat Model
llm = init_chat_model(
    model = "mistral-small-latest",
    temperature=0,
    max_retries=2
)
# result = llm.invoke("Why do parrots talk")
# print(result.content)


#Emebdding Model
# llm_embedding = MistralAIEmbeddings(
#     model = "mistral-embed"
# )
# result2 = llm_embedding.embed_query("Going to Learn Gen AI") 
# print(len(result2)) 

# texts = [
#    	"I am Happy",
# 	"Hello your name is Y",
# 	"You are pretty"
#    ]
# result3 = llm_embedding.embed_documents(texts) 
# print(len(result3))

#Chat Model with saving chat history

personality_selector = {
    "1":[SystemMessage(content = "You are a Funny Assistant")],
    "2":[SystemMessage(content = "You are a Angry Assistant")],
    "3":[SystemMessage(content = "You are a Teacher Assistant")],
    "4":[SystemMessage(content = "You are a Pirate Assistant")]
}

choice = input("Choose an Assistant:" \
"1. Funny Assitant" \
"2. Angry Assistant" \
"3. Teacher Assistant" \
"4. Pirate Assistant")

messages = personality_selector[choice]

while True:
    prompt = input("You: ")
    messages.append(HumanMessage(content = prompt))
    if prompt == "0":
        break
    response = llm.invoke(messages)
    messages.append(AIMessage(content = response.content))
    print("AI: ", response.content)
    messages = messages[-10:]


#Saves Chat History on Text File
with open("chat_history.txt", "w",encoding="utf-8") as file:
    for msg in messages:
        file.write(msg.content + "\n")

#Saves Chat History on json format
chat_h = []

for msg in messages:
    chat_h.append(
        {
            "Type":type(msg).__name__,
            "Message":msg.content
        }
    )
with open("chat_history.json", "w", encoding="utf-8") as file:
    json.dump(chat_h, file, indent=4, ensure_ascii=False)
    







