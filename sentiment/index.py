from textblob import TextBlob
import nltk


sentences = [
    "I love studying programming in javascript ",
    "This project is very challenging!",
    "School na scam"
]

for text in sentences:
    blob = TextBlob(text)
    sentiment = blob.sentiment.polarity
    print(f"Sentiment Score:{sentiment}")
    if sentiment > 0:
        print("-> Positive\n")
    elif sentiment < 0:
        print("-> Negative\n")
    else:
        print("-> Neutral\n")