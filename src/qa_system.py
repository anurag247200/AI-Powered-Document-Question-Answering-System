
from transformers import pipeline

qa_model = pipeline(
    "question-answering",
    model="distilbert-base-cased-distilled-squad"
)

def generate_answer(question, context):
    result = qa_model(
        question=question,
        context=context
    )

    return result["answer"]
