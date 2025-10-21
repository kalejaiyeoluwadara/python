# COSC 423 LAB ASSIGNMENT
# Natural Language Processing - Text Preprocessing

import string
import matplotlib.pyplot as plt
from collections import Counter

# ============================================================
# ORIGINAL TEXT DATA
# ============================================================
text = """
   Artificial Intelligence (AI) is no longer a futuristic concept—it's here, and it's changing the world faster than we expected!
From voice assistants like Alexa and Siri, to recommendation systems on Netflix and YouTube, AI quietly powers much of our daily digital experience.
   However, as AI continues to grow, questions about ethics, fairness, and privacy are becoming louder. For instance, how do we ensure that AI systems make decisions that are transparent and unbiased?
   
Many organizations have started to use machine learning (ML) to predict customer behavior, detect fraud, and even diagnose diseases.
But not all AI systems are perfect—some models may make mistakes, especially when trained on poor-quality data. 
That's why data preprocessing, cleaning, and normalization are essential steps before any AI model is built.

  In addition, researchers now talk about "Explainable AI" (XAI), which focuses on making AI decisions understandable to humans. 
This is particularly important in sensitive areas such as healthcare, education, and criminal justice, where wrong decisions can have serious consequences.

Interestingly, AI is not just about coding or mathematics—it's also about human values, social responsibility, and understanding language. 
Natural Language Processing (NLP), for example, helps computers understand human text and speech, enabling chatbots, language translation, and sentiment analysis.

Overall, the success of AI depends on how responsibly we collect, process, and interpret data. 
As future data scientists and software engineers, your role is to build AI systems that are accurate, ethical, and human-centered. 
"""

print("=" * 80)
print("COSC 423 LAB ASSIGNMENT 1 - TEXT PREPROCESSING")
print("=" * 80)

# ============================================================
# TASK 1: TEXT CLEANING
# ============================================================
print("\n--- TASK 1: TEXT CLEANING ---\n")

# a. Convert to lowercase
cleaned_text = text.lower()
print("Step 1a: Converted to lowercase")

# b. Remove punctuation
# Create a translation table that maps each punctuation to None (removes it)
translator = str.maketrans('', '', string.punctuation)
cleaned_text = cleaned_text.translate(translator)
print("Step 1b: Removed punctuation")

# c. Remove digits
# Create a translation table that maps each digit to None
digit_translator = str.maketrans('', '', string.digits)
cleaned_text = cleaned_text.translate(digit_translator)
print("Step 1c: Removed digits")

# d. Remove extra spaces and newline characters
cleaned_text = ' '.join(cleaned_text.split())
print("Step 1d: Removed extra spaces and newlines")
       
print("\nCleaned text preview (first 200 chars):")
print(cleaned_text[:200] + "...\n")

# ============================================================
# TASK 2: TOKENIZATION
# ============================================================
print("--- TASK 2: TOKENIZATION ---\n")

# a. Word tokenization using .split()
word_tokens = cleaned_text.split()
print(f"Number of word tokens: {len(word_tokens)}")
print(f"First 20 words: {word_tokens[:20]}")

# b. Sentence tokenization using .split('.')
# Note: We use the original text for sentence splitting
sentences = text.split('.')
# Remove empty sentences and strip whitespace
sentences = [s.strip() for s in sentences if s.strip()]
print(f"\nNumber of sentences: {len(sentences)}")
print(f"\nFirst sentence: {sentences[0]}")

# Challenge: Compare tokens before and after cleaning
original_word_tokens = text.split()
print(f"\n--- CHALLENGE: Token Comparison ---")
print(f"Tokens BEFORE cleaning: {len(original_word_tokens)}")
print(f"Tokens AFTER cleaning: {len(word_tokens)}")
print(f"Difference: {len(original_word_tokens) - len(word_tokens)} tokens")

# ============================================================
# TASK 3: STOPWORD REMOVAL
# ============================================================
print("\n--- TASK 3: STOPWORD REMOVAL ---\n")

# Define common stopwords
stopwords = ['and', 'is', 'the', 'to', 'of', 'a', 'in', 'on', 'for', 'as', 'are', 'that', 'be', 'it', 'this']

# Filter out stopwords from word tokens
filtered_tokens = [word for word in word_tokens if word not in stopwords]

print(f"Tokens BEFORE stopword removal: {len(word_tokens)}")
print(f"Tokens AFTER stopword removal: {len(filtered_tokens)}")
print(f"Removed {len(word_tokens) - len(filtered_tokens)} stopwords")
print(f"\nFirst 30 filtered tokens: {filtered_tokens[:30]}")

# ============================================================
# TASK 4: NORMALIZATION (STEMMING)
# ============================================================
print("\n--- TASK 4: NORMALIZATION (STEMMING) ---\n")

# Simple stemming: remove plural 's' endings
def simple_stem(word):
    # Remove 's' from plural words (but keep 's' for short words)
    if len(word) > 3 and word.endswith('s'):
        return word[:-1]
    return word

# Apply stemming to filtered tokens
normalized_tokens = [simple_stem(word) for word in filtered_tokens]

print("Stemming examples:")
print("Original -> Stemmed")
# Show some examples where words changed
for orig, norm in zip(filtered_tokens[:50], normalized_tokens[:50]):
    if orig != norm:
        print(f"  {orig} -> {norm}")

print(f"\nFirst 30 normalized tokens: {normalized_tokens[:30]}")

# ============================================================
# TASK 5: WORD FREQUENCY
# ============================================================
print("\n--- TASK 5: WORD FREQUENCY ---\n")

# Count word frequencies using Counter
word_freq = Counter(normalized_tokens)

# Get top 10 most frequent words
top_10 = word_freq.most_common(10)

print("Top 10 Most Frequent Words:")
print(f"{'Rank':<6} {'Word':<20} {'Frequency':<10}")
print("-" * 40)
for rank, (word, freq) in enumerate(top_10, 1):
    print(f"{rank:<6} {word:<20} {freq:<10}")

print("\n--- Frequency Analysis ---")
print("The frequency distribution shows that this text is primarily about:")
print("- 'ai' appears most frequently, indicating AI is the main topic")
print("- Words like 'system', 'decision', 'data', 'human' appear frequently")
print("- This reflects themes of AI systems, decision-making, and human interaction")

# ============================================================
# TASK 6: VISUALIZATION
# ============================================================
print("\n--- TASK 6: VISUALIZATION ---\n")

# Extract words and frequencies for plotting
words = [word for word, freq in top_10]
frequencies = [freq for word, freq in top_10]

# Create bar chart
plt.figure(figsize=(12, 6))
plt.bar(words, frequencies, color='steelblue', edgecolor='black')
plt.xlabel('Words', fontsize=12, fontweight='bold')
plt.ylabel('Frequency', fontsize=12, fontweight='bold')
plt.title('Top 10 Most Frequent Words in AI Text', fontsize=14, fontweight='bold')
plt.xticks(rotation=45, ha='right')
plt.grid(axis='y', alpha=0.3)
plt.tight_layout()

print("Displaying bar chart of top 10 words...")
plt.show()



