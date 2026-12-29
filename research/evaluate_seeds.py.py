
import RNA
import pandas as pd


experiments = {
    "Uniform": "UACCAGACUCCGGUGACGCGCUUUCGUGGGUAUUUGGGCG",

    "BP Energy": "AUAGGCGAGCCGGCGCCGAAAACGCGUAGGAACGCUUCUC",

    "GC Heavy": "AACCGGCAACCACGCCAAAAAAAGGCGAGGAAGCCGGAAA",

    "LinearBP": "CCUGGGACCAACACCUCCCCCCCAGGUCUUCCUCCCACCC",
}


target = "..(((((..((.((((.......)))).))..)))))..."

results = []

for strategy, sequence in experiments.items():

    fc = RNA.fold_compound(sequence)

    mfe_structure, mfe_energy = fc.mfe()

    fc.exp_params_rescale(mfe_energy)
    fc.pf()

    target_energy = fc.eval_structure(target)
    target_probability = fc.pr_structure(target)
    ensemble_defect = fc.ensemble_defect(target)

    gc_content = (
        (sequence.count("G") + sequence.count("C"))
        / len(sequence)
    ) * 100

    results.append({
        "Strategy": strategy,
        "Sequence": sequence,
        "GC Content (%)": round(gc_content, 2),
        "MFE Structure": mfe_structure,
        "MFE Energy": mfe_energy,
        "Target Energy": target_energy,
        "Target Probability": target_probability,
        "Ensemble Defect": ensemble_defect,
    })

df = pd.DataFrame(results)

print(df.to_string(index=False))

df.to_csv("seed_evaluation.csv", index=False)

print("\nResults saved to seed_evaluation.csv")
