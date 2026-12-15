import json

from deepeval.metrics import AnswerRelevancyMetric,FaithfulnessMetric,ContextualRelevancyMetric,GEval
from deepeval.test_case import LLMTestCase, SingleTurnParams
from deepeval import evaluate
from deepeval.evaluate import CacheConfig


with open("results.jsonl", "r", encoding="utf-8") as file:
    results = [json.loads(line) for line in file]
    

test_cases = []

for i, result in enumerate(results, start=1):
    
    context = result["context"]
    if isinstance(context, str):
        retrieval_context = [context]
    else:
        retrieval_context = context
        
    test_case = LLMTestCase(
        input=result["question"],
        actual_output=result["actual_answer"],
        expected_output=result["expected_answer"],
        retrieval_context=retrieval_context
    )
    test_cases.append(test_case)
    
answer_relevancy = AnswerRelevancyMetric(threshold=0.7)
context_relevancy = ContextualRelevancyMetric(threshold=0.7)
faithfulness = FaithfulnessMetric(threshold=0.7)
correctness = GEval(
    name="Correctness",
    criteria=(
        "Determine whether the actual output is factually correct based on the expect output"
    ),
    evaluation_params=[
        SingleTurnParams.ACTUAL_OUTPUT,
        SingleTurnParams.EXPECTED_OUTPUT
    ],
    threshold=0.7
)
    
evaluation_results = evaluate(
    test_cases=test_cases,
    metrics=[
        answer_relevancy,
        context_relevancy,
        faithfulness,
        correctness
    ],
    cache_Config=CacheConfig(
        use_cache=False,
        write_cache=False
    )
) 


evaluated_results = []
for i, (original_result, test_result) in enumerate(zip(results, evaluation_results.test_results), start=1):
    
    answer_relevancy_score = None
    faithfulness_score = None
    context_relevancy_score = None
    correctness_score = None
    
    
    for metric in test_result.metrics_data or []:
        metric_name = metric.name.strip().lower()
        
        if metric_name == "answer relevancy":
            answer_relevancy_score = metric.score
        elif metric_name == "faithfulness":
            faithfulness_score = metric.score
        elif metric_name == "contextual relevancy":
            context_relevancy_score = metric.score
        elif metric_name.startswith("correctness"):
            correctness_score = metric.score
            
    evaluated_result = {
        **original_result,
        "answer_relevancy": answer_relevancy_score,
        "faithfulness": faithfulness_score,
        "context_relevancy": context_relevancy_score,
        "correctness": correctness_score
    } 
    evaluated_results.append(evaluated_result)
    

with open("evaluated_results1.jsonl", "w", encoding="utf-8") as file:
    for result in evaluated_results:
        file.write(json.dumps(result, ensure_ascii=False) + "\n")
        
print(f"Evaluation results saved to 'evaluated_results.json'")