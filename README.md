# NetSage AI – Network Diagnosis Assistant

## Project Overview

NetSage AI is an AI-assisted network troubleshooting system designed to identify the root cause of common network configuration and connectivity problems.

The system analyzes predefined network fault cases, predicts the possible root cause, allows human review of the AI diagnosis, and evaluates the overall diagnostic accuracy.

## Objectives

- Automate basic network fault diagnosis.
- Identify the root cause of network problems.
- Compare AI-generated diagnoses with expected faults.
- Support human validation of AI predictions.
- Measure the accuracy of the diagnosis system.
- Generate an evaluation report automatically.

## Project Workflow

Network Fault Cases  
↓  
AI Diagnosis  
↓  
Rule-Based Verification  
↓  
AI Results  
↓  
Human Review  
↓  
Evaluation  
↓  
Final Evaluation Report

## Project Files

- `cases.csv` – Contains network troubleshooting test cases.
- `diagnose.py` – Performs network fault diagnosis.
- `diagnose_prompt.md` – Contains the diagnosis prompt/instructions.
- `rule_checker.py` – Performs rule-based checking.
- `ai_results.csv` – Stores AI diagnosis results.
- `review.py` – Allows human review of AI diagnoses.
- `human_review.csv` – Stores human review decisions.
- `evaluate.py` – Calculates diagnostic performance.
- `evaluation_report.csv` – Stores the final evaluation results.

## Human-in-the-Loop Review

The system provides three review decisions:

1. Accepted
2. Edited
3. Rejected

This allows a human reviewer to validate the AI-generated diagnosis before the final evaluation.

## Evaluation Results

Total AI Diagnoses: 30

Correct Diagnoses: 28

Incorrect Diagnoses: 2

Accuracy: 93.33%

## Technologies Used

- Python
- CSV
- Rule-Based Network Diagnosis
- AI-Assisted Diagnosis
- Human-in-the-Loop Validation

## Conclusion

NetSage AI demonstrates how AI-assisted diagnosis can be combined with rule-based verification and human review for network troubleshooting.

The system successfully diagnosed 28 out of 30 test cases, achieving an overall accuracy of 93.33%.
## Responsible AI and Human Validation

NetSage AI follows a human-in-the-loop approach for responsible use of AI in network troubleshooting.

AI-generated diagnoses are reviewed before corrective actions are accepted. The review process checks for unsupported assumptions, invented network details, unsafe configuration changes, and incorrect diagnoses.

Five representative AI responses were reviewed and documented in `responsible_ai_log.md` to demonstrate how human validation improves the safety and reliability of AI-assisted network troubleshooting.

### Responsible AI Principles
- Evidence-based diagnosis
- Human validation of AI recommendations
- No invented network information
- Verification before configuration changes
- Safe and reversible corrective actions
- Human control over final troubleshooting decisions