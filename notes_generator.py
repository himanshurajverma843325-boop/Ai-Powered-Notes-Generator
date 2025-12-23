import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize, sent_tokenize
from collections import Counter
import re

def generate_notes(text, num_sentences=5):
    text = re.sub(r'\s+', ' ', text)

    sentences = sent_tokenize(text)
    words = word_tokenize(text.lower())

    stop_words = set(stopwords.words('english'))
    words = [w for w in words if w.isalnum() and w not in stop_words]

    word_freq = Counter(words)

    sentence_scores = {}
    for sent in sentences:
        for word in word_tokenize(sent.lower()):
            if word in word_freq:
                sentence_scores[sent] = sentence_scores.get(sent, 0) + word_freq[word]

    summary = sorted(sentence_scores, key=sentence_scores.get, reverse=True)[:num_sentences]

    return summary

if __name__ == "__main__":
    print("✅ Program started")

    with open("sample_input.txt", "r", encoding="utf-8") as file:
        text = file.read()

    print("✅ File read successfully")
    print("Text length:", len(text))

    notes = generate_notes(text)

    print("\n📝 Generated Notes:\n")
    for i, line in enumerate(notes, 1):
        print(f"{i}. {line}")

