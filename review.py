import csv
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
AI_RESULTS_FILE = BASE_DIR / "ai_results.csv"
REVIEW_FILE = BASE_DIR / "human_review.csv"


def load_results():
    if not AI_RESULTS_FILE.exists():
        print("ai_results.csv not found.")
        return []

    with AI_RESULTS_FILE.open("r", encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def save_review(row, decision, corrected_fault, notes):
    file_exists = REVIEW_FILE.exists()

    with REVIEW_FILE.open("a", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=[
                "case_id",
                "expected_fault",
                "ai_root_cause",
                "review_decision",
                "corrected_fault",
                "review_notes",
            ],
        )

        if not file_exists:
            writer.writeheader()

        writer.writerow({
            "case_id": row["case_id"],
            "expected_fault": row["expected_fault"],
            "ai_root_cause": row["ai_root_cause"],
            "review_decision": decision,
            "corrected_fault": corrected_fault,
            "review_notes": notes,
        })


def main():
    print("NetSage AI Human Review")
    print("=======================")

    results = load_results()

    if not results:
        return

    for i, row in enumerate(results, start=1):
        print(f"\nRecord {i}")
        print(f"Case ID        : {row['case_id']}")
        print(f"Expected Fault : {row['expected_fault']}")
        print(f"AI Root Cause  : {row['ai_root_cause']}")

    choice = input("\nEnter record number to review: ").strip()

    if not choice.isdigit() or int(choice) < 1 or int(choice) > len(results):
        print("Invalid record number.")
        return

    row = results[int(choice) - 1]

    print("\nReview Decision")
    print("1. Accepted")
    print("2. Edited")
    print("3. Rejected")

    decision_input = input("Choose 1, 2, or 3: ").strip()

    decision_map = {
        "1": "Accepted",
        "2": "Edited",
        "3": "Rejected"
    }

    if decision_input not in decision_map:
        print("Invalid decision.")
        return

    decision = decision_map[decision_input]

    corrected_fault = ""
    notes = ""

    if decision == "Edited":
        corrected_fault = input("Enter corrected root cause: ")
        notes = input("Enter review note: ")

    elif decision == "Rejected":
        corrected_fault = input("Enter correct root cause: ")
        notes = input("Explain why AI diagnosis was rejected: ")

    else:
        corrected_fault = row["ai_root_cause"]
        notes = "AI diagnosis accepted by human reviewer."

    save_review(row, decision, corrected_fault, notes)

    print("\nReview saved successfully to:")
    print(REVIEW_FILE)


if __name__ == "__main__":
    main()