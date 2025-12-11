import spacy
import nltk
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
import string
import sys
import os

nltk.download('punkt')
nltk.download('stopwords')

nlp = spacy.load("en_core_web_sm")

def summarize_text(input_text, summary_ratio=0.3):
    doc = nlp(input_text)
    sentences = list(doc.sents)
    stop_words = set(stopwords.words("english"))
    punctuation = set(string.punctuation)

    word_frequencies = {}
    for word in word_tokenize(input_text.lower()):
        if word not in stop_words and word not in punctuation:
            word_frequencies[word] = word_frequencies.get(word, 0) + 1

    max_freq = max(word_frequencies.values())
    for word in word_frequencies:
        word_frequencies[word] /= max_freq

    sentence_scores = {}
    for sent in sentences:
        for word in word_tokenize(sent.text.lower()):
            if word in word_frequencies:
                sentence_scores[sent] = sentence_scores.get(sent, 0) + word_frequencies[word]

    summary_length = max(1, int(len(sentences) * summary_ratio))
    selected_sentences = sorted(sentence_scores, key=sentence_scores.get, reverse=True)[:summary_length]
    selected_sentences = sorted(selected_sentences, key=lambda s: s.start)
    return " ".join([s.text for s in selected_sentences])



with open(file_path, "r") as f:
    input_text = f.read()

summary = summarize_text(input_text)
print(summary)
