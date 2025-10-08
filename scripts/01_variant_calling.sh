#!/bin/bash
set -e
echo "Simulating variant calling..."
mkdir -p data/output
echo -e "chr1\t123\tA\tT" > data/output/sample.vcf
echo "✅ Variant calling done: data/output/sample.vcf"

