# Assignment 04: NLP and Transformers

End-to-end NLP and Transformer implementation built from scratch in Python, NumPy, Gensim, Scikit-learn, and TensorFlow/Keras without pretrained models.

## Problems Covered

- Problem 1: Lowercased text, removed punctuation and NLTK English stopwords, built a sorted vocabulary, and encoded documents into integer token sequences.
- Problem 2: Built Bag of Words (CountVectorizer) and TF-IDF (TfidfVectorizer) matrices and compared cosine similarity between the first two documents.
- Problem 3: Trained a CBOW Word2Vec model (vector size 50, window 3, 100 epochs) with Gensim to inspect embeddings, nearest neighbors, and pairwise word similarities.
- Problem 4: Implemented numerically stable softmax and scaled dot-product attention from scratch using NumPy with HackerRank-style stdin parsing.
- Problem 5: Extended scaled dot-product attention into multi-head self-attention (4 heads, d_model 16, head dimension 4) in pure NumPy.
- Problem 6: Built and trained a 2-block Transformer encoder classifier from scratch on the IMDb movie review dataset (vocab 10,000, max length 200, 5 epochs), achieving 87.48% validation accuracy and 86.91% test accuracy.

## Key Results

- BoW / TF-IDF matrix shape: (6, 19)
- Cosine similarity (BoW): 0.4472 | TF-IDF: 0.2807
- Multi-head attention input/output shape: (2, 5, 16)
- IMDb Transformer: Train Acc 0.9489 | Val Acc 0.8748 | Test Acc 0.8691 | Test Loss 0.3153


