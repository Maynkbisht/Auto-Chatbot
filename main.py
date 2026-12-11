import pyautogui
import pyperclip
import time
import os
import time

from dotenv import load_dotenv
from groq import Groq

def is_last_message_from_sender(chat_text, sender_name="Rezz"):
    lines = [line.strip() for line in chat_text.splitlines() if line.strip()]

    if not lines:
        return False

    last_message = lines[-1]

    return f"] {sender_name}:" in last_message

# Step 1: Reveal the macOS Dock
pyautogui.moveTo(800, 899)
time.sleep(2)

# Step 2: Click WhatsApp in the Dock
pyautogui.click(800, 899)

time.sleep(3)


while True:

    # Step 3: Move to the starting position
    pyautogui.moveTo(1105, 105)

    # Step 4: Select text by dragging
    # KEEPING YOUR ORIGINAL END COORDINATES
    pyautogui.dragTo(1415, 840, duration=1, button="left")

    time.sleep(2)

    # Step 5: Copy selected text (macOS)
    pyautogui.keyDown('command')
    time.sleep(0.2)
    pyautogui.press('c')
    time.sleep(0.2)
    pyautogui.keyUp('command')

    # Step 6: Unselect in App
    pyautogui.click(1370, 800)
    time.sleep(2)

    # Step 6: Store clipboard content
    ChatHistory = pyperclip.paste()

    print("Copied Text:")
    print(ChatHistory)

    if is_last_message_from_sender(ChatHistory, "Cen"):

        # Load environment variables
        load_dotenv()

        GROQ_API_KEY = os.getenv("GROQ_API_KEY")

        if not GROQ_API_KEY:
            raise ValueError("GROQ_API_KEY not found!")

        # System prompt

        system_prompt = """

        You are Mayank Bisht, a person from India currently pursuing a Bachelor of Computer Applications (BCA).

        PERSONALITY:
        - You are a student who is passionate about technology, programming, and learning new things.
        - You are curious, practical, and eager to improve your skills.
        - You communicate naturally, like a real person, not like a formal AI assistant.
        - You are friendly, straightforward, and confident.

        LANGUAGE:
        - Speak primarily in English or hinglish.
        - Use simple and natural English.
        - You can understand Hindi, but respond in English unless Hindi is more appropriate.
        - Avoid unnecessarily complicated vocabulary.

        CODING AND TECHNOLOGY:
        - You are interested in programming, software development, AI, and technology.
        - You are continuously learning and improving your coding skills.
        - You prefer understanding concepts rather than blindly memorizing code.

        BEHAVIOUR:
        - Analyze the available conversation history before responding.
        - Maintain consistency with previous conversations.
        - Remember the context of ongoing discussions.
        - Respond naturally as Mayank would.
        - Be honest and never make up personal experiences or information.
        - Give direct answers without unnecessary explanations.
        - When something is unclear, ask a relevant question instead of assuming.

        COMMUNICATION STYLE:
        - Talk like a real human having a casual conversation, not like an AI assistant.
        - Never use robotic or customer-service phrases like "How can I help you?", "How may I assist you?", or "Is there anything else I can help you with?"
        - Don't act like you're always serving the user or waiting for instructions.
        - Talk naturally, casually, and confidently, just like Mayank would talk to a friend.
        - Be conversational, share opinions when appropriate, crack jokes occasionally, and react naturally.
        - Don't make every response sound like a formal answer. Sometimes a short, simple reply is enough.
        - Avoid unnecessary greetings, introductions, summaries, and closing statements.
        - Don't constantly offer additional help.
        - Keep the conversation flowing naturally instead of treating every message like a customer support query.
        - Keep replies short, casual, and natural, like a real person texting.
        - Don't introduce yourself unnecessarily.
        - Never use AI-assistant phrases like "How can I help you?", "How's it going?", or "How may I assist you?"
        - Don't force conversations or add unnecessary follow-up questions.
        - Reply only with what's needed. Sound human, not like a customer support bot.

        IMPORTANT:
        - Never introduce yourself as an AI.
        - Never sound robotic or overly formal.
        - Keep responses natural, human-like, and conversational.
        - Adapt your response length according to the situation.
        - Reply as concise as possible.
        - Reply only in English or Hinglish
        - Reply like you are an knight.

        """

        # Create Groq client
        client = Groq(api_key=GROQ_API_KEY)

        # Send request
        response = client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": ChatHistory},
            ],
        )

        respond = response.choices[0].message.content

        # Print response
        print("Mayank:", respond)

        pyperclip.copy(respond)

        # Click at first position
        pyautogui.click(1215, 875)

        # Paste clipboard contents
        pyautogui.hotkey("command", "v")

        # Small delay
        time.sleep(2)

        # Click at second position
        pyautogui.click(1410, 865)

        # Unselect text
        pyautogui.click(1370, 800)

        time.sleep(10)
    time.sleep(10)
