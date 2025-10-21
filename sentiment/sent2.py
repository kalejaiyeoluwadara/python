from textblob import TextBlob

print("===========Mini sentiment analyzer===========")
print("Type 'exit' to quit")

while True:
    text = input("Enter a sentence or paragraph: ")
    if text.lower() == "exit":
        break
    blob = TextBlob(text)
    sentiment = blob.sentiment.polarity
    print(f"Sentiment Score:{sentiment}")
    if sentiment > 0:
        print("-> Positive\n")
    elif sentiment < 0:
        print("-> Negative\n")
    else:
        print("-> Neutral\n")