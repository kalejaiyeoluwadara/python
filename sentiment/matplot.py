from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
import matplotlib.pyplot as plt
import pandas as pd

# Initialize VADER sentiment analyzer
analyzer = SentimentIntensityAnalyzer()

with open('article.txt','r',encoding='utf-8') as f:
    lines = f.readlines()

    lines = [line.strip() for line in lines if line.strip()]

    print("Sample lines:")
    print(lines[:5])

sentiments = []
for line in lines:
    # VADER returns a dictionary with neg, neu, pos, and compound scores
    scores = analyzer.polarity_scores(line)
    sentiment = scores['compound']  # compound score ranges from -1 (negative) to +1 (positive)
    positive = scores['pos']
    negative = scores['neg']
    neutral = scores['neu']
    sentiments.append({
        'Text':line, 
        'Sentiment':sentiment, 
        'Positive':positive,
        'Negative':negative,
        'Neutral':neutral
    })

df = pd.DataFrame(sentiments)
print(df.head())

df.plot(kind='bar', x='Text', y=['Sentiment', 'Positive', 'Negative', 'Neutral'], figsize=(12, 6))
plt.title('VADER Sentiment Analysis')
plt.xlabel('Text')
plt.ylabel('Score')
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.show()
