# Sentiment Spy: Mission Report
# A simple chatbot that analyzes the sentiment of user input

from textblob import TextBlob

# Store conversation data
conversation_history = []

def analyze_sentiment(text):
    """Analyze text sentiment: positive, negative, or neutral"""
    blob = TextBlob(text)
    polarity = blob.sentiment.polarity
    if polarity > 0:
        return "Positive 😊"
    elif polarity < 0:
        return "Negative 😞"
    else:
        return "Neutral 😐"

def show_report():
    """Generate a simple report of all analyzed sentiments"""
    total = len(conversation_history)
    if total == 0:
        print("\nNo messages analyzed yet.")
        return

    positive = sum(1 for x in conversation_history if "Positive" in x["sentiment"])
    negative = sum(1 for x in conversation_history if "Negative" in x["sentiment"])
    neutral = total - positive - negative

    print("\n📊 Sentiment Report:")
    print(f"Total messages: {total}")
    print(f"Positive: {positive}")
    print(f"Negative: {negative}")
    print(f"Neutral: {neutral}")

print("🤖 Hello! I'm Sentiment Spy.")
print("Type 'report' to see stats, 'reset' to clear data, or 'exit' to quit.\n")

while True:
    user_input = input("You: ")

    if user_input.lower() == "exit":
        show_report()
        print("\nGoodbye, agent! 🕵️‍♂️")
        break
    elif user_input.lower() == "report":
        show_report()
    elif user_input.lower() == "reset":
        conversation_history = []
        print("✅ Data reset complete.")
    else:
        sentiment = analyze_sentiment(user_input)
        conversation_history.append({"text": user_input, "sentiment": sentiment})
        print("Sentiment Spy:", sentiment)
