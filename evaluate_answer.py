
from answer import answer, MODEL
from eval_dataset import EVALUATION_DATASET

print("\n" + "=" * 65)
print("             RAG ANSWER EVALUATION REPORT")
print("=" * 65)
print("LLM MODEL:", MODEL)

for number, item in enumerate(EVALUATION_DATASET, start=1):

    question = item["question"]
    expected_points = item["expected_points"]
    answerable = item["answerable"]

    generated_answer, hits = answer(question)

    print("\n" + "-" * 65)
    print(f"TEST CASE {number}: {question}")
    print("-" * 65)

    print("\nGENERATED ANSWER:\n")
    print(generated_answer)

    print("\nRETRIEVED DOCUMENTS:")
    for chunk, score in hits:
        print(f"  - {chunk['source']} (similarity: {score:.3f})")

    print("\nEXPECTED POINTS:")
    if expected_points:
        for point in expected_points:
            print(f"  - {point}")
    else:
        print("  - The question should be rejected.")

    if answerable:
        print("\nEXPECTED BEHAVIOUR: Answer using the documents")
    else:
        print("\nEXPECTED BEHAVIOUR: Reject the question")

print("\n" + "=" * 65)
print("             EVALUATION COMPLETED")
print("=" * 65)
