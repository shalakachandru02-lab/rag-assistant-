
from rag import retrieve
from eval_dataset import EVALUATION_DATASET

TOP_K = 4
THRESHOLD = 0.35

retrieval_hits = 0
answerable_questions = 0
correct_rejections = 0

for item in EVALUATION_DATASET:
    question = item["question"]
    expected_source = item["expected_source"]
    answerable = item["answerable"]

    results = retrieve(question, k=TOP_K)

    best_score = results[0][1] if results else 0

    retrieved_sources = [
        chunk["source"] for chunk, score in results
    ]

    print("\nQuestion:", question)
    print("Expected source:", expected_source)
    print("Retrieved sources:", retrieved_sources)
    print("Best similarity score:", round(best_score, 3))

    if answerable:
        answerable_questions += 1

        if expected_source in retrieved_sources:
            retrieval_hits += 1
            print("Retrieval result: PASS")
        else:
            print("Retrieval result: FAIL")

    else:
        if not results or best_score < THRESHOLD:
            correct_rejections += 1
            print("Out-of-scope result: PASS")
        else:
            print("Out-of-scope result: FAIL")

print("\n========== EVALUATION SUMMARY ==========")

if answerable_questions:
    hit_rate = retrieval_hits / answerable_questions
    print(
        f"Retrieval Hit@{TOP_K}: "
        f"{retrieval_hits}/{answerable_questions} "
        f"({hit_rate:.0%})"
    )

print(
    "Correct out-of-scope rejections:",
    correct_rejections,
    "/",
    len(EVALUATION_DATASET) - answerable_questions
)
