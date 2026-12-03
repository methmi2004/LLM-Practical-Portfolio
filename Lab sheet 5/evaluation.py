
import json
import csv
import statistics

from rag_pipeline import (
    ask_basic,
    ask_university
)


# ----------------------------------
# EVALUATION DATASET
# ----------------------------------

# Each question must have a manually
# verified relevant source document.

with open("evaluation_dataset.json", "r",
          encoding="utf-8") as file:

    dataset = json.load(file)


def calculate_metrics(results):

    recall_scores = []
    reciprocal_ranks = []
    correctness_scores = []
    latencies = []

    for item in results:

        retrieved = item["retrieved_docs"]

        relevant_sources = {
            name.lower()
            for name in item["relevant_sources"]
        }

        retrieved_sources = [
            doc.metadata.get(
                "filename", ""
            ).lower()
            for doc in retrieved
        ]

        # Recall@5 using relevant source documents
        relevant_found = sum(
            1 for name in set(retrieved_sources)
            if name in relevant_sources
        )

        recall = (
            relevant_found / len(relevant_sources)
            if relevant_sources else 0
        )

        recall_scores.append(recall)

        # MRR
        reciprocal_rank = 0

        for rank, filename in enumerate(
            retrieved_sources,
            start=1
        ):

            if filename in relevant_sources:

                reciprocal_rank = 1 / rank
                break

        reciprocal_ranks.append(
            reciprocal_rank
        )

        # Human-annotated correctness
        if item.get("answer_correct") is not None:

            correctness_scores.append(
                float(item["answer_correct"])
            )

        latencies.append(item["latency"])

    return {
        "Recall@5": statistics.mean(recall_scores),
        "MRR": statistics.mean(reciprocal_ranks),
        "Answer correctness": (
            statistics.mean(correctness_scores)
            if correctness_scores else None
        ),
        "Average latency (seconds)": statistics.mean(latencies)
    }


# ----------------------------------
# RUN EVALUATION
# ----------------------------------

def run_evaluation():

    basic_results = []
    enhanced_results = []

    for question_data in dataset:

        question = question_data["question"]

        print("\nQuestion:", question)

        # Basic RAG
        basic = ask_basic(question)

        basic["relevant_sources"] = (
            question_data["relevant_sources"]
        )

        basic["answer_correct"] = (
            question_data.get("basic_correct")
        )

        basic_results.append(basic)

        # Enhanced RAG
        enhanced = ask_university(question)

        enhanced["relevant_sources"] = (
            question_data["relevant_sources"]
        )

        enhanced["answer_correct"] = (
            question_data.get("enhanced_correct")
        )

        enhanced_results.append(enhanced)

        print("Basic answer:", basic["answer"])
        print("Enhanced answer:", enhanced["answer"])

    basic_metrics = calculate_metrics(
        basic_results
    )

    enhanced_metrics = calculate_metrics(
        enhanced_results
    )

    print("\n========== EVALUATION RESULTS ==========")

    print("\nBASIC RAG")

    for metric, value in basic_metrics.items():
        print(metric, ":", value)

    print("\nENHANCED RAG")

    for metric, value in enhanced_metrics.items():
        print(metric, ":", value)

    # Save comparison
    with open(
        "evaluation_results.csv",
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.writer(file)

        writer.writerow([
            "Metric",
            "Basic RAG",
            "Enhanced RAG"
        ])

        for metric in basic_metrics:

            writer.writerow([
                metric,
                basic_metrics[metric],
                enhanced_metrics[metric]
            ])

    print("\nResults saved to evaluation_results.csv")


if __name__ == "__main__":

    run_evaluation()
