import time

import pyautogui
import pyperclip
from openai import OpenAI


# Create the OpenAI client so the program can send requests to the API.
client = OpenAI(api_key="<Your Key Here>")


# These are the screen coordinates used by pyautogui.
# You found these positions by checking your mouse location on the screen.
CHROME_ICON = (1639, 1412)
CHAT_START = (972, 202)
CHAT_END = (2213, 1278)
COPY_AREA = (1994, 281)
MESSAGE_BOX = (1808, 1328)


def last_message_is_from_sender(chat_log, sender_name="Rohan Das"):
    # Check whether the copied chat contains the sender's name.
    return sender_name in chat_log


def generate_reply(chat_history):
    # Send the chat history to OpenAI and ask it to create the next reply.
    completion = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a person named Raj who speaks Nepali, Hindi, and English. "
                    "You are from Nepal and now you are in the United States for your "
                    "master's in computer science. You are a coder. "
                    "Read the chat history and reply like a real human. "
                    "Output only the next text message."
                ),
            },
            {
                "role": "system",
                "content": "Do not start like this [21:02, 12/6/2024] Rohan Das:",
            },
            {"role": "user", "content": chat_history},
        ],
    )
    # Return only the text part of the response.
    return completion.choices[0].message.content


def copy_chat_from_screen():
    # Move to the top of the chat area.
    pyautogui.moveTo(CHAT_START[0], CHAT_START[1])
    # Drag the mouse to select the messages on the screen.
    pyautogui.dragTo(CHAT_END[0], CHAT_END[1], duration=2.0, button="left")
    # Copy the selected text.
    pyautogui.hotkey("ctrl", "c")
    time.sleep(2)
    # Click once to remove the text selection highlight.
    pyautogui.click(COPY_AREA[0], COPY_AREA[1])
    # Get the copied text from the clipboard and return it.
    return pyperclip.paste()


def send_message(message):
    # Put the generated reply into the clipboard.
    pyperclip.copy(message)
    # Click inside the message box.
    pyautogui.click(MESSAGE_BOX[0], MESSAGE_BOX[1])
    time.sleep(1)
    # Paste the reply.
    pyautogui.hotkey("ctrl", "v")
    time.sleep(1)
    # Press Enter to send the message.
    pyautogui.press("enter")


# Open the chat window by clicking the Chrome icon.
pyautogui.click(CHROME_ICON[0], CHROME_ICON[1])
time.sleep(1)

# Keep checking for new messages forever.
while True:
    # Wait a few seconds before checking again.
    time.sleep(5)

    # Copy the current chat text from the screen.
    chat_history = copy_chat_from_screen()
    print(chat_history)

    # If the last message is from the other person, generate and send a reply.
    if last_message_is_from_sender(chat_history):
        reply = generate_reply(chat_history)
        print(reply)
        send_message(reply)
