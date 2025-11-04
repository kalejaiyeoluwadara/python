# Import libraries
import nltk
from nltk.sentiment.vader import SentimentIntensityAnalyzer
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

nltk.download('vader_lexicon')

#Initialize Sentiment Analyzer
sia = SentimentIntensityAnalyzer()

# Example dataset
sentences = [
    "I love this new phone! The camera is amazing.",
    "This product is okay, nothing special though.",
    "I hate how slow this laptop is 😤",
    "The customer service was wonderful!",
    "Worst purchase ever. I regret buying this.",
    "Not bad, but could have been better.",
    "Absolutely fantastic experience!",
    "I am disappointed with the quality.",
    "Totally worth the money!",
    "I wouldn’t recommend this to anyone."
]


data = []
for sentence in sentences:
    score = sia.polarity_scores(sentence)
    score['text'] = sentence
    data.append(score)

df = pd.DataFrame(data)
print(df)

def categorize(compound):
    if compound >= 0.05:
        return 'Positive'
    elif compound <= -0.05:
        return 'Negative'
    else:
        return 'Neutral'

df['sentiment'] = df['compound'].apply(categorize)

#Visualization 1: Sentiment distribution
plt.figure(figsize=(7, 4))
sns.countplot(data=df, x='sentiment', palette='coolwarm')
plt.title('Sentiment Distribution')
plt.xlabel('Sentiment')
plt.ylabel('Number of Sentences')
plt.show()

#Visualization 2: Compound scores bar chart
plt.figure(figsize=(10, 6))
sns.barplot(data=df, x='compound', y='text', palette='viridis')
plt.title('Compound Sentiment Scores by Sentence')
plt.xlabel('Compound Score')
plt.ylabel('Sentence')
plt.show()
