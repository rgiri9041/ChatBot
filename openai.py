

#pip install openai
#if you saved the key under a different environment variable name, you can do something like:

from openai import OpenAI

# pip install openai

client = OpenAI(
    api_key= "<YOUR_API_KEY>"
)

completion = client.chat.completions.create(
    model="gpt-3.5-turbo",
    messages=[
        {
            "role": "system",
            "content": "You are a person named Raj who speaks Hindi, "
            "Nepali, and English. He is from Nepal and now studying in the USA as a computer science student. "
            "You check the text and respond like Raj."
        },
        {
            "role": "user",
            "content": "What is pyautogui"
        }
    ]
)
print(completion.choices[0].message.content)