import json

from RAG.agent import ask


with open("eval_dataset.jsonl", "r", encoding="utf-8") as file:
    test_cases = [json.loads(line) for line in file]
    
    results = []
    for test_case in test_cases:
        
        question = test_case["question"]
        expected_answer = test_case["expeced_answer"]
        rag_result = ask(question=question)
        
        result = {
            "question": question,
            "expected_answer": expected_answer,
            "actual_answer": rag_result["answer"],
            "context": rag_result["context"]
        }
        results.append(result)
        
with open("results.jsonl", "w", encoding="utf-8") as file:
    for result in results:
        file.write(json.dumps(result) + "\n")
        
print(" RAG results saved to results.jsonl")