"""Simple baseline exercise for Python and data literacy."""

scores = [72, 85, 68, 90, 76]

print("AI & Data Intelligence — Baseline Exercise")
print("Sample scores:", scores)
print("Number of records:", len(scores))
print("Total:", sum(scores))
print("Average:", round(sum(scores) / len(scores), 2))
print("Highest:", max(scores))
print("Lowest:", min(scores))

average = sum(scores) / len(scores)
if average >= 80:
    print("Interpretation: The sample average is 80 or above.")
else:
    print("Interpretation: The sample average is below 80.")
