import csv
import json
from pathlib import Path
from rule_checker import check_case

BASE_DIR = Path(__file__).resolve().parent
CASES_FILE = BASE_DIR / "cases.csv"
PROMPT_FILE = BASE_DIR / "diagnose_prompt.md"
RESULTS_FILE = BASE_DIR / "ai_results.csv"


def load_cases():
    with CASES_FILE.open("r", encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def load_prompt_template():
    return PROMPT_FILE.read_text(encoding="utf-8")


def build_prompt(template, case):
    return (
        template
        .replace("{{symptom}}", case["symptom"])
        .replace("{{show_command_output}}", case["show_command_output"])
    )


def print_case(case):
    print("\nSelected Case")
    print("-------------")
    print(f"Case ID        : {case['case_id']}")
    print(f"Symptom        : {case['symptom']}")
    print(f"Evidence       : {case['show_command_output']}")
    print(f"Expected Fault : {case['expected_fault']}")
    print(f"OSI Layer      : {case['osi_layer']}")
    print(f"Concept        : {case['concept']}")
    print(f"Severity       : {case['severity']}")


def print_rule_check(case):
    findings = check_case(case["symptom"], case["show_command_output"])
    print("\nRule Checker Result")
    print("-------------------")
    for i, item in enumerate(findings, start=1):
        print(f"Finding {i}")
        print(f"Fault        : {item['fault']}")
        print(f"Next command : {item['next_command']}")
        print(f"Severity     : {item['severity']}")


def save_ai_result(case, ai_response):
    file_exists = RESULTS_FILE.exists()

    with RESULTS_FILE.open("a", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=[
                "case_id",
                "symptom",
                "expected_fault",
                "ai_root_cause",
                "confidence",
                "evidence",
                "next_command",
                "fix_steps",
            ],
        )

        if not file_exists:
            writer.writeheader()

        writer.writerow(
            {
                "case_id": case["case_id"],
                "symptom": case["symptom"],
                "expected_fault": case["expected_fault"],
                "ai_root_cause": ai_response.get("root_cause", ""),
                "confidence": ai_response.get("confidence", ""),
                "evidence": ai_response.get("evidence", ""),
                "next_command": ai_response.get("next_command", ""),
                "fix_steps": " | ".join(ai_response.get("fix_steps", []))
                if isinstance(ai_response.get("fix_steps"), list)
                else ai_response.get("fix_steps", ""),
            }
        )


def main():
    print("NetSage AI Diagnosis Assistant")
    print("==============================")

    cases = load_cases()
    template = load_prompt_template()

    print(f"\nLoaded {len(cases)} cases from cases.csv")
    case_id = input("Enter case ID to diagnose (1-30): ").strip()

    case = next((c for c in cases if c["case_id"] == case_id), None)

    if case is None:
        print("Invalid case ID.")
        return

    print_case(case)
    print_rule_check(case)

    prompt = build_prompt(template, case)

    print("\nAI Prompt")
    print("---------")
    print(prompt)

    print("\nHuman-in-the-loop step")
    print("----------------------")
    print("Copy the prompt above into ChatGPT.")
    print("Then paste ONLY the JSON diagnosis below.")
    print("When finished, enter END on a new line.\n")

    lines = []
    while True:
        line = input()
        if line.strip() == "END":
            break
        lines.append(line)

    raw = "\n".join(lines).strip()

    if not raw:
        print("No AI response entered. Nothing was saved.")
        return

    try:
        ai_response = json.loads(raw)
    except json.JSONDecodeError as e:
        print(f"Invalid JSON. Result not saved: {e}")
        return

    save_ai_result(case, ai_response)

    print("\nSaved successfully to:")
    print(RESULTS_FILE)
    print("\nA human reviewer should now accept, edit, or reject this diagnosis.")


if __name__ == "__main__":
    main()
