import os
import openai

openai.api_key = os.getenv("OPENAI_API_KEY")

while True:
    prompt = input("\n Introduce una pregunta: ")
    if prompt == "salir":
        break
    completion = openai.Completion.create(engine = "gpt-3.5-turbo-instruct",
                                          prompt = prompt,
                                          n = 1,
                                          max_tokens = 500)
    print(completion.choices[0].text)