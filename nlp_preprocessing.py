import string
import nltk

nltk.download('stopwords', quiet=True)
nltk.download('punkt', quiet=True)
nltk.download('punkt_tab', quiet=True)

from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize

def preprocess_text(text):
    print("=" * 50)
    print("ORIGINAL TEXT:")
    print(text)

    # Step 1: Lowercase
    text_lower = text.lower()
    print("\nSTEP 1 - Lowercase:")
    print(text_lower)

    # Step 2: Remove punctuation
    text_no_punct = text_lower.translate(str.maketrans('', '', string.punctuation))
    print("\nSTEP 2 - Remove Punctuation:")
    print(text_no_punct)

    # Step 3: Tokenize
    tokens = word_tokenize(text_no_punct)
    print("\nSTEP 3 - Tokenized:")
    print(tokens)

    # Step 4: Remove stopwords
    stop_words = set(stopwords.words('english'))
    filtered_tokens = [word for word in tokens if word not in stop_words]
    print("\nSTEP 4 - After Stopword Removal:")
    print(filtered_tokens)

    print("\nFINAL CLEANED TEXT:")
    print(' '.join(filtered_tokens))
    print("=" * 50)

    return filtered_tokens


if __name__ == "__main__":
    sample_text = "Hello, World! This is a sample text. The quick brown fox jumps over the lazy dog. NLP is an amazing field of study!"
    preprocess_text(sample_text)
