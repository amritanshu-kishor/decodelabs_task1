# Simple Python Chatbot

This project is a basic rule-based chatbot that runs in the terminal. It reads
the user's message, converts it to lowercase, and returns a predefined response.

## Features

- Responds to predefined messages such as `hello` and `who are you`
- Ignores extra spaces and differences in letter case
- Shows a default response when a message is not recognized
- Ends the conversation when the user enters `bye`

## Run the Project

Make sure Python is installed, then run:

```bash
python chatbot.py
```

Example:

```text
CHATBOT
YOU: hello
BOT: hi
YOU: bye
Goodbye
```

## Why I Chose a Dictionary Instead of If-Else

I used a dictionary to store messages and their responses:

```python
responses = {
    "hello": "hi",
    "hey": "hello",
    "who are you": "your assistant"
}
```

A dictionary keeps the input and its matching response together. The chatbot
can find a response with one lookup:

```python
responses.get(user, "Sorry, I am not able to answer that at the moment")
```

Using `if-elif-else` would require a separate condition for every supported
message. As more responses are added, that approach becomes longer, repetitive,
and harder to maintain. With a dictionary, adding a new response only requires
adding one key-value pair. It also makes the code easier to read and provides a
simple default response through the `get()` method.

## How It Works

1. The chatbot asks the user for a message.
2. `strip()` removes extra spaces.
3. `lower()` makes matching case-insensitive.
4. The dictionary returns the matching response.
5. If no match exists, `get()` returns the default response.
