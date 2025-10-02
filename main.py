import openai

openai.api_key = "sk-your-api-key"

def chat_with_gpt(prompt):
    response = openai.Completion.create(
        engine="gpt-4",
        prompt=prompt,
        max_tokens=150,
        n=1,
        stop=None,
        temperature=0.8,
    )

    message = response.choices[0].message.content.strip()
    return message

if _name_ == "_main_":
    user_input = input("Enter your prompt: ")
    response = chat_with_gpt(user_input)
    print("ChatGPT:", response)
