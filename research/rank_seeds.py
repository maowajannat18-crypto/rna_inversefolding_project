
import pandas as pd

# Read the evaluation results
df = pd.read_csv("seed_evaluation.csv")

# Rank by target probability (higher is better),
# then ensemble defect (lower is better),
# then target energy (lower is better).

ranked = df.sort_values(
    by=[
        "Target Probability",
        "Ensemble Defect",
        "Target Energy"
    ],
    ascending=[False, True, True]
)

ranked = ranked.reset_index(drop=True)
ranked.insert(0, "Rank", range(1, len(ranked) + 1))

print("\nENERGY-AWARE SEED RANKING\n")
print(
    ranked[
        [
            "Rank",
            "Strategy",
            "Target Probability",
            "Ensemble Defect",
            "Target Energy"
        ]
    ].to_string(index=False)
)

ranked.to_csv("ranked_seeds.csv", index=False)

print("\nRanking saved to ranked_seeds.csv")
