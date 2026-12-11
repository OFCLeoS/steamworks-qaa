from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from pathlib import Path

DATA_PATH = Path("data/")

documents = []
document_ids = []

for file_path in DATA_PATH.rglob("*.md"):
    content = file_path.read_text(encoding="utf-8")

    documents.append(content)
    document_ids.append(str(file_path))

print(f"Loaded {len(documents)} documents")

vectorizer = TfidfVectorizer(stop_words="english")
document_vectors = vectorizer.fit_transform(documents)

def retrieve_tfidf(query, k=5):

    query_vector = vectorizer.transform([query])

    similarities = cosine_similarity(query_vector,document_vectors).flatten()

    # We sort the documents by order of relevance
    ranked_indices = similarities.argsort()[::-1][:k]

    return [
        {
            "id": document_ids[i],
            "text": documents[i],
            "score": float(similarities[i])
        }
        for i in ranked_indices
    ]