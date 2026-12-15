# RAG Evaluation System

Implementation of an AI RAG agent and evaluate the answers and the behavior with the help of DeepEval evaluation metrics:<br/>
    
* Build a RAG tool using agent with system prompt and structured response
* Evaluate answer relevancy, context relevancy, faithfulness and corrctness of the agent`s answers



## Technology Stack

| Component  | Technology |
| ------------- | ------------- |
| Evaluation  | DeepEval  |
| LLM  | OpenAI  |
| Backend  | Python and LangChain  |



## Prerequisites
- API Keys:
	- OpenAI


## Installation

Create Conda environment, install requirements:
```
python -m venv .venv
source .venv\Scripts\activate
pip install -r requirements.tx
```

## Run App

Produce answers using Rag agent for all test cases in the dataset:

```
python evaluation\eval_runner.py
```


evaluate each test case separately (slower):
```
python evaluation\eval_all_metrics.py 
```

OR

evaluate all test cases in one place (faster):
```
python evaluation\eval_all_metrics_fast.py  
```

Create the evaluation summary:

```
python evaluation\eval_summary.py
```
 

## Project Structure

1. RAG/file_reader.py using PyMuPDF to extract text chunks
2. RAG/indexing.py embeds the text chunks and stores them in LangChain InMemoryVectorStore.
3. RAG/tools.py contains a retrieval tool
4. RAG/agent.py builds the LangChain agent and calls the retrieval tool. It returns a structured response including answer and context.
5. evaluation calls the RAG over all dataset rows and saves JSONL output

## Evaluation Metrics

| Metric  | DeepEval Metric | Args | Description |
| ------------- | ------------- | ------------- | ------------- |
| Answer Relevancy  | AnswerRelevancyMetric  | question + output answer  | Checks whether the answer addresses the question or not   |
| Context Relevancy  | ContextualRelevancyMetric  | retrieved context + question  | Checks whether the retrieved context is useful for answering the question or not   |
| Faithfulness  | FaithfulnessMetric  | retrieved context + output answer  | Checks whether the retrieved context supports the answer or not  |
| Correctness  | GEval  | output answer + expected answer  | Checks whether the output answer is factually correct based on expected answer or not  |



## Evaluation Dataset


`eval_dataset.jsonl`: A small dataset centered on one PDF (`Penguins_ACL.pdf`) including 20 test cases.
Each test case contains `question` and `expected_answer` fields.


## Evaluation Results

Evaluation results over 20 test cases using following parameters:<br/>
    * `vector store similarity search k = 2`

| Metric  | Score | 
| ------------- | ------------- |
| answer_relevancy  | 1.0  | 
| context_relevancy  | 1.0  | 
| faithfulness  | 0.78  | 
| correctness  | 0.91  | 

