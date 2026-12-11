import json
import time
import csv
import os
from collections import defaultdict
import tfidf
from main import generate, get_contexts_only

K = 5

OUTPUT_DIR = "evaluation_results"

os.makedirs(OUTPUT_DIR, exist_ok=True)

# Retrieval quality

def precision_at_k(retrieved, relevant, k=5):

    for item in retrieved:
        print(item)
    retrieved_ids = [
        os.path.basename(doc["id"]) for doc in retrieved[:k]
    ]

    relevant_count = sum(
        1 for doc_id in retrieved_ids
        if doc_id in relevant
    )

    return relevant_count / k


def recall_at_k(retrieved, relevant, k=5):

    if not relevant:
        return 0

    retrieved_ids = [
        os.path.basename(doc["id"]) for doc in retrieved[:k]
    ]

    relevant_count = sum(
        1 for doc_id in retrieved_ids
        if doc_id in relevant
    )

    return relevant_count / len(relevant)


def reciprocal_rank(retrieved, relevant, k=5):

    retrieved_ids = [
        os.path.basename(doc["id"]) for doc in retrieved[:k]
    ]

    for rank, doc_id in enumerate(retrieved_ids, start=1):

        if doc_id in relevant:
            return 1 / rank

    return 0

# Efficiency
def measure_llm(question):

    start = time.perf_counter()

    generate(question)

    end = time.perf_counter()

    response_time = end - start

    return response_time

def measure_tfdif(question):

    start = time.perf_counter()

    tfidf.retrieve_tfidf(question)

    end = time.perf_counter()

    response_time = end - start

    return response_time

with open("questions.json", "r", encoding="utf-8") as file:
    questions = json.load(file)
    llm_retrieved = []
    tfidf_retrieved = []
    relevant_documents = []
    for question in questions:
        for doc in question["relevant_documents"]:
            if question["relevant_documents"] not in relevant_documents:
                relevant_documents.append(question["relevant_documents"])
                
        llm_output = get_contexts_only(question["question"])
        for output in llm_output:
            if output not in llm_retrieved:
                llm_retrieved.append(output)
        
        tfidf_output = tfidf.retrieve_tfidf(question["question"])
        for output in tfidf_output:
            if output not in tfidf_retrieved:
                tfidf_retrieved.append(output)
            
    llm_pk = precision_at_k(llm_retrieved, relevant_documents)
    llm_rk = recall_at_k(llm_retrieved, relevant_documents)
    llm_rr = reciprocal_rank(llm_retrieved, relevant_documents)
            
    tfidf_pk = precision_at_k(relevant_documents, relevant_documents)
    tfidf_rk = recall_at_k(relevant_documents, relevant_documents)
    tfidf_rr = reciprocal_rank(relevant_documents, relevant_documents)
    
    print("Retrieval quality:")
    print(f"Precision@K (K = 5):\n- LLM: {llm_pk}\n- NLP: {tfidf_pk}")
    print(f"Recall@K (K = 5):\n- LLM: {llm_rk}\n- NLP: {tfidf_rk}")
    print(f"Mean Reciprocal Rank:\n- LLM: {llm_rr}\n- NLP: {tfidf_rr}")
    
    print("Efficiency:")
    llm_total_time = 0
    tfidf_total_time = 0
    count = 0
    
    for question in questions:
        llm_total_time += measure_llm(question["question"])
        tfidf_total_time += measure_tfdif(question["question"])
        count += 1
    
    print(f"Average response times:\n- LLM: {1.0*llm_total_time/count}\n- NLP: {1.0*tfidf_total_time/count}")