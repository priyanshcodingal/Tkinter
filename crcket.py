import numpy as np 

print("="*55)
print(" INDIA vs AUSTRALIA -- ODI SERIES ANAYSER")
print("="*55)

india = np.array([287,312,198,345,267,389,223,301,278,334])
australia = np.array([287,312,198,345,267,389,223,301,278,314])

print("\n RAW SCORE CARD")
print(f"{'match':<10} {'india':>8} {'australia':>12} {'winner':>15}")
print("-"*55)
for i in range(10):

    winner = "India" if india[i] > australia[i] else "Australia"

    print(f"Match {i+1:<4} {india[i]:>8} {australia[i]:>12} {winner:>15}")
def stats(team,name):
    print(f"\n {name}-- PERFORMANCE STATS")
    print("-"*35)
    print(f"average score : {np.mean(team):>1f}")
    print(f"Highest score : {np.max(team)} (match{np.argmax(team)+1})")
    print(f"lowest score : {np.min(team)} (match{np.argmin(team)+1})")
    print(f"Std deviation : {np.std(team):.1f}")
    print(f"total runs : {np.sum(team)}")

    top = np.argsort(team[::-1][:3])
    print("Top 3 Scores :",team[top])
    print("in matches : ",[f"match{i+1}" for i in top])

stats(india, "INDIA")
stats(australia, "AUSTRALIA")
diff = india - australia
iw, aw = np.sum(diff>0), np.sum(diff<0)

print("\n HEAD TO HEAD RESULT")
print("-"*35)
print("India wins :",iw)
print("Australia wins : ",aw)