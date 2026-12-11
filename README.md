# Auto-ChatBot 
### Because apparently, even replying to WhatsApp messages is too much work.

Auto-ChatBot is a macOS desktop automation project that copies WhatsApp chat messages, sends them to an AI model, gets a reply, and pastes it back into WhatsApp.

Basically, it lets AI do your talking while you pretend you're busy doing something important.

No, it doesn't understand your relationships. No, it won't save you from awkward conversations. But at least you'll have something to reply with.

## Features

- **WhatsApp Automation:** Automatically copies chat text. Your mouse does the work. You take the credit.
- **Sender Detection:** Checks whether the last visible message is from a configured sender. Because context matters. Sometimes.
- **AI-Generated Replies:** Uses Groq to generate conversational replies. Finally, someone who knows what to say.
- **Automatic Pasting:** Copies the generated response and pastes it straight into WhatsApp.
- **Gemini Support:** An optional alternative AI client, because having a backup brain never hurts.
- **Helper Scripts:** Tools for testing API clients and finding mouse coordinates. Very exciting stuff.

## 🛠️ Tech Stack

- **PyAutoGUI** – Controls your mouse and keyboard. Your computer's new unpaid intern.
- **Pyperclip** – Handles clipboard operations. The professional copy-paste department.
- **Groq** – Generates AI-powered replies. The actual brain of this operation.
- **python-dotenv** – Keeps API keys in a `.env` file instead of exposing your secrets to the entire internet.
- **Google Gemini** – Optional AI alternative. Because one artificial brain might not be enough.

## Requirements

Before getting started, make sure you have:

- macOS (Windows users, sorry, this particular circus is Mac-only).
- Python 3.10 or newer.
- WhatsApp Desktop open and visible.
- A Groq API key.
- A Gemini API key (only if you want to use `gemini_client.py`).
- Accessibility and Screen Recording permissions for Terminal or VS Code.

And preferably, a WhatsApp conversation where you actually want to send something.

## Installation

### Step 1: Clone the repository

```bash
git clone YOUR_REPOSITORY_URL
cd Auto-ChatBot
```

### Step 2: Create a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

A virtual environment: because Python packages also need personal space.

### Step 3: Install dependencies

```bash
python -m pip install --upgrade pip
python -m pip install pyautogui pyperclip python-dotenv groq google-genai
```

### Step 4: Configure API keys

Create a `.env` file in the project directory:

```dotenv
GROQ_API_KEY=your_groq_api_key
GEMINI_API_KEY=your_gemini_api_key
```

Only `GROQ_API_KEY` is required for `main.py`.

**IMPORTANT:** Don't upload your `.env` file to GitHub. Your API keys are secrets, not public announcements.

## macOS Permissions

Since this project literally controls your computer, macOS might get a little suspicious.

Fair enough.

Grant the following permissions:

1. Open **System Settings → Privacy & Security → Accessibility**.
2. Enable Terminal or VS Code.
3. Open **Screen Recording** permissions if required.
4. Restart Terminal or VS Code after granting permissions.

Without these permissions, your script might just sit there contemplating existence.

## Configure Screen Coordinates

Here's where things get interesting.

This project uses fixed screen coordinates to interact with WhatsApp. That means it doesn't magically understand where buttons are. It just knows where you told it they should be.

If you change your display resolution, scaling, window size, or WhatsApp layout, things can go spectacularly wrong.

Use `get_cursor.py` to find the coordinates:

```bash
./.venv/bin/python get_cursor.py
```

Move your mouse to the desired position and note the coordinates.

Update the relevant positions in `main.py`.

Important locations include:

- WhatsApp icon in the macOS Dock.
- Starting and ending points for selecting chat text.
- WhatsApp message input box.
- Send button.
- Safe click position for dismissing selections.

**Pro tip:** Don't randomly change coordinates unless you enjoy watching your mouse click absolutely everything except what you intended.

## ▶️ Running the Project

Ready to let artificial intelligence handle your social responsibilities?

Run:

```bash
./.venv/bin/python -u main.py
```

To stop the automation:

```text
Control + C
```

Because sometimes even AI needs supervision.

## Helper Scripts

| Script | Purpose |
|---|---|
| `get_cursor.py` | Finds your mouse coordinates. The project's navigation system. |
| `groq_client.py` | Tests the Groq API connection. Checks whether the brain is alive. |
| `gemini_client.py` | Tests the Gemini API connection. Backup brain inspection. |
| `tempCodeRunnerFile.py` | Temporary runner file. We don't ask too many questions. |

Run them using:

**Find cursor position**
```bash
./.venv/bin/python get_cursor.py
```

**Test Groq**
```bash
./.venv/bin/python groq_client.py
```

**Test Gemini**
```bash
./.venv/bin/python gemini_client.py
```

## Configuration

### Change the sender name

Inside `main.py`, you'll find:

```python
if is_last_message_from_sender(ChatHistory, "Cen"):
```

Replace `"Cen"` with the sender name you're targeting.

Because not every message deserves an automated response. Some deserve silence.

### Change the AI model

The current Groq model is:

```text
openai/gpt-oss-20b
```

Feel free to change it to another compatible model if you update the configuration accordingly.

## Project Structure

```text
Auto-ChatBot/
│
├── main.py                 # The mastermind. Controls the entire operation.
├── groq_client.py          # Groq API testing.
├── gemini_client.py        # Gemini API testing.
├── get_cursor.py           # Mouse coordinate detective.
├── tempCodeRunnerFile.py   # Temporary code runner.
│
├── .env                    # API keys. Keep this away from GitHub.
├── .gitignore              # Tells Git what NOT to expose.
└── .venv/                  # Python virtual environment.
```

## Security & Common Sense

A few things before you accidentally turn a small automation project into a cybersecurity incident:

- Never commit your `.env` file.
- Never expose your API keys on GitHub.
- Add `.env` and `.venv/` to `.gitignore`.
- If you've already exposed an API key, revoke it and generate a new one.
- Review generated replies before trusting automation blindly.
- Remember that PyAutoGUI controls your actual desktop. It doesn't know the difference between a WhatsApp message and a potentially disastrous click.

## Known Limitations

- Works with macOS desktop automation.
- Relies on fixed screen coordinates.
- Sensitive to display resolution, scaling, and window positioning.
- Requires WhatsApp Desktop to be visible.
- Requires appropriate macOS permissions.
- Not a background WhatsApp bot. Your desktop needs to cooperate.

In short: It works beautifully when everything is exactly where it expects it to be. Move one window, and suddenly we're debugging a mouse.

---

## The Ultimate Goal

Automate repetitive WhatsApp replies using AI.

**Less typing. Less effort. More pretending you're actually available.**

*Disclaimer: The AI generates the replies. You are still responsible for the consequences.*