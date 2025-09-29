#!/usr/bin/env python3
import csv
from collections import defaultdict

# Load CSV data
data = []
with open('results/main_results_summary.csv', 'r') as f:
    reader = csv.DictReader(f)
    data = list(reader)

# Group by tool and calculate averages
tools = defaultdict(list)
for row in data:
    tools[row['LLM_Tool']].append(row)

print("AI Tool Performance Comparison")
print("=" * 40)

for tool, rows in tools.items():
    reliability = sum(float(r['Reliability_Score']) for r in rows) / len(rows)
    quality = sum(float(r['Code_Quality_Score']) for r in rows) / len(rows)
    coverage = sum(float(r['Line_Coverage_Percent']) for r in rows) / len(rows)
    tests = sum(int(r['Tests_Total']) for r in rows) / len(rows)
    
    print(f"\n{tool.upper()}:")
    print(f"  Reliability: {reliability:.2f}/5.0")
    print(f"  Quality:     {quality:.2f}/5.0") 
    print(f"  Coverage:    {coverage:.1f}%")
    print(f"  Tests:       {tests:.0f}")

# Find winner
scores = {}
for tool, rows in tools.items():
    score = (sum(float(r['Reliability_Score']) for r in rows) + 
             sum(float(r['Code_Quality_Score']) for r in rows) +
             sum(float(r['Edge_Case_Coverage_Percent']) for r in rows)/20) / len(rows)
    scores[tool] = score

winner = max(scores, key=scores.get)
print(f"\n🏆 WINNER: {winner.upper()} (Score: {scores[winner]:.2f})")