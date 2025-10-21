# from collections import Counter
import re
from collections import Counter
import matplotlib.pyplot as plt

def convert_to_lowercase(text):
    text = text.lower()
    return text

def remove_punctuation(text):
    return re.sub(r'[^\w\s]','',text)

def clean_text(text):
    text = convert_to_lowercase(text)
    text = remove_punctuation(text)
    return text



text = """
    Artificial Intelligence (AI) is Changing the way we live and work.
    AI helps in language translation, chatbot, and data analysis.
 """
clean_text = clean_text(text)
stop_words = ['and','is','in','the','we','of','a']

def remove_stop_words(text,stop_words):
    words = text.split()
    return [word for word in words if word not in stop_words]

remove_stop_words = remove_stop_words(clean_text,stop_words)
print(remove_stop_words)

print("=======Word Count=======")

word_count = Counter(remove_stop_words)
print(word_count)

most_common_words = word_count.most_common(5)
words = [w for w, c in most_common_words]
counts = [c for w, c in most_common_words]


plt.bar(words,counts)
plt.title("Top 5 Most Common Words")
plt.show()