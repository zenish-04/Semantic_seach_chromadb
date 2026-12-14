from idlelib.squeezer import count_lines_with_wrapping

from openai import OpenAI
from torchgen import model

client=OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama",
)
messages=[{
    "role":"system",
    "content":"You are a helpful assistant and keep your answers short",
}]
while True:
    user_input=input("You:")
    if user_input.lower()=="quit":
        break
    messages.append({
        "role":"user",
        "content":user_input,
    })
    response=client.chat.completions.create(
        model="llama3.1:8b",
        messages=messages,
    )
    reply=response.choices[0].message.content
    messages.append(
        {
            "role":"assistant",
            "content":reply,
        }
    )
    print("Bot:",reply)