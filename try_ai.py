# try_ai.py  (quick manual check, not part of the app)
from modules.ai_assistant import (
    answer_question,
    build_findings,
    explain_findings,
    get_provider,
)
from modules.data_loader import load_dataset

df = load_dataset("sample_data/messy_customers.csv")
findings = build_findings(df)

provider = get_provider()
ready, message = provider.check()
print("AI STATUS:", message, "\n")

print("=== EXPLANATION ===")
result = explain_findings(findings, provider=provider)
print(result["text"])
print(f"\n[source: {result['source']}]  error: {result['error']}")
print("Numbers not found in the findings:", result["unsupported_numbers"])

print("\n=== QUESTION 1 (answer IS in the findings) ===")
q1 = answer_question(findings, "How many duplicate rows are there and which column has the most missing values?",
                     provider=provider)
print(q1["text"], "\nUnsupported numbers:", q1["unsupported_numbers"])

print("\n=== QUESTION 2 (answer is NOT in the findings) ===")
q2 = answer_question(findings, "What is the average salary?", provider=provider)
print(q2["text"], "\nUnsupported numbers:", q2["unsupported_numbers"])