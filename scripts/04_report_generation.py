from jinja2 import Template
import pandas as pd

variants = pd.read_csv("data/output/classified_variants.csv")
template = Template("Report:\n{% for v in variants %}{{ v.chrom }}:{{ v.pos }} {{ v.ref }}>{{ v.alt }} ({{ v.annotation }})\n{% endfor %}")
report = template.render(variants=variants.to_dict(orient='records'))

with open("data/output/final_report.txt", "w") as f:
    f.write(report)

print("✅ Report generated: data/output/final_report.txt")

