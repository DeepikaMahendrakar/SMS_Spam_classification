import re
import nltk

from nltk.corpus import stopwords
from nltk.stem import PorterStemmer


# Download stopwords if not already available
try:
    stop_words = set(stopwords.words('english'))
except LookupError:
    nltk.download('stopwords', quiet=True)
    stop_words = set(stopwords.words('english'))


# Initialize Porter Stemmer
ps = PorterStemmer()


# Complete text preprocessing function
def preprocess_text(text):

    # 1. Convert to lowercase
    text = text.lower()

    # 2. Remove special characters
    text = re.sub(r'[^a-zA-Z\s]', '', text)

    # 3. Tokenization
    words = text.split()

    # 4. Stopword removal
    words = [word for word in words if word not in stop_words]

    # 5. Stemming
    words = [ps.stem(word) for word in words]

    # 6. Join tokens
    clean_text = ' '.join(words)

    return clean_text