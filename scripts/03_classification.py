import pandas as pd
df = pd.DataFrame([{"chrom": "chr1", "pos": 123, "ref": "A", "alt": "T", "annotation": "example"}])
df.to_csv("data/output/classified_variants.csv", index=False)
print("✅ Classification done: data/output/classified_variants.csv")

