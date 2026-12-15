import json
from statistics import mean

with open("evaluated_results.jsonl", "r", encoding="utf-8") as file:
    results = [json.loads(line) for line in file]
    
    
metrics = [
    "answer_relevancy",
    "faithfulness",
    "context_relevancy",
    "correctness"
]
threshold = 0.7

for metric in metrics:
    
    scores = [result[metric] for result in results]
    average_score = mean(scores)
    passed = sum(score >= threshold for score in scores)
    failed = len(scores) - passed
    pass_rate = passed / len(scores) * 100
    
    print(metric.replace("_", " ").title())
    print(f"Average Score: {average_score:.2f}")
    print(f"Passed       : {passed}/{len(scores)}")
    print(f"Failed       : {failed}/{len(scores)}")
    print(f"Pass RAte    : {pass_rate:.1f}%")
    
    
experiment = {
    "experiment": "experiment_k2",
    "retriever_k": 2,
    "number_of_test_cases" : len(results),

    "metrics":{
        "answer_relevancy": mean(r["answer_relevancy"] for r in results),
        "faithfulness":mean(r["faithfulness"] for r in results),
        "context_relevancy":mean(r["context_relevancy"] for r in results),
        "correctness":mean(r["correctness"] for r in results),
    }
}

with open("experiment.jsonl", "w", encoding="utf-8") as file:
    json.dump(experiment, file, indent=4)