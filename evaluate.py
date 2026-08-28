import csv
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

AI_RESULTS_FILE = BASE_DIR / "ai_results.csv"
REVIEW_FILE = BASE_DIR / "human_review.csv"
REPORT_FILE = BASE_DIR / "evaluation_report.csv"


def read_csv(file_path):
    if not file_path.exists():
        return []

    with file_path.open("r", encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def main():
    print("NetSage AI Evaluation")
    print("=====================")

    ai_results = read_csv(AI_RESULTS_FILE)
    reviews = read_csv(REVIEW_FILE)

    if not ai_results:
        print("No AI results found.")
        return

    total = len(ai_results)

    correct = 0

    for row in ai_results:
        expected = row.get("expected_fault", "").strip().lower()
        predicted = row.get("ai_root_cause", "").strip().lower()

        if expected == predicted:
            correct += 1

    incorrect = total - correct

    accepted = 0
    edited = 0
    rejected = 0

    for row in reviews:
        decision = row.get("review_decision", "").strip().lower()

        if decision == "accepted":
            accepted += 1
        elif decision == "edited":
            edited += 1
        elif decision == "rejected":
            rejected += 1

    accuracy = (correct / total) * 100 if total else 0

    print(f"\nTotal AI Diagnoses : {total}")
    print(f"Correct Diagnoses  : {correct}")
    print(f"Incorrect Diagnoses: {incorrect}")
    print(f"Accuracy           : {accuracy:.2f}%")

    print("\nHuman Review Summary")
    print("--------------------")
    print(f"Accepted : {accepted}")
    print(f"Edited   : {edited}")
    print(f"Rejected : {rejected}")

    with REPORT_FILE.open("w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)

        writer.writerow(["Metric", "Value"])
        writer.writerow(["Total AI Diagnoses", total])
        writer.writerow(["Correct Diagnoses", correct])
        writer.writerow(["Incorrect Diagnoses", incorrect])
        writer.writerow(["Accuracy (%)", f"{accuracy:.2f}"])
        writer.writerow(["Human Accepted", accepted])
        writer.writerow(["Human Edited", edited])
        writer.writerow(["Human Rejected", rejected])

    print("\nEvaluation report saved successfully to:")
    print(REPORT_FILE)


if __name__ == "__main__":
    main()