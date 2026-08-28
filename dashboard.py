import csv
from collections import Counter
import matplotlib.pyplot as plt

# Read network cases
with open("cases.csv", "r", encoding="utf-8-sig") as file:
    reader = csv.DictReader(file)
    cases = list(reader)

# Count cases based on networking concept
concepts = [case["concept"] for case in cases]
issue_counts = Counter(concepts)

print("\nNetSage AI - Issue Type Dashboard")
print("--------------------------------")

for issue, count in issue_counts.items():
    print(f"{issue}: {count}")

# Create bar chart
plt.figure(figsize=(10, 6))

plt.bar(
    issue_counts.keys(),
    issue_counts.values()
)

plt.title("NetSage AI - Network Issue Type Distribution")
plt.xlabel("Network Issue Type")
plt.ylabel("Number of Cases")

plt.xticks(rotation=45, ha="right")
plt.tight_layout()

plt.savefig("issue_dashboard.png")

print("\nDashboard saved as issue_dashboard.png")

plt.show()