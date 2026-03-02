import time

# Allow max 3 requests per 60 seconds
MAX_REQUESTS = 3
TIME_WINDOW = 60  # seconds

request_timestamps = []

def is_rate_limited():
    global request_timestamps
    current_time = time.time()

    # Remove old timestamps
    request_timestamps = [
        ts for ts in request_timestamps
        if current_time - ts < TIME_WINDOW
    ]

    if len(request_timestamps) >= MAX_REQUESTS:
        return True

    request_timestamps.append(current_time)
    return False


def chatbot(message):
    if is_rate_limited():
        return "⚠️ Rate limit exceeded. Please try again later."
    return f"AI response to: {message}"


while True:
    user_input = input("You: ")

    if user_input.lower() == "exit":
        break

    response = chatbot(user_input)
    print("Bot:", response)