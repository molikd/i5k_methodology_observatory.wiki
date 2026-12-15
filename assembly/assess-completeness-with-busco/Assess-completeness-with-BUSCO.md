# Assess completeness with BUSCO

BUSCO checks whether conserved marker genes expected for a chosen lineage are detectable in a resource. Use it to characterize what is recoverable from a given assembly or annotation and to compare like-for-like releases. Combining BUSCO with contiguity, base accuracy, and curation evidence gives a more informative review than any single score.

## Set up a comparable assessment

1. Confirm whether your input FASTA contains genomic sequence, predicted proteins, or transcripts. Use genome mode for an assembly, proteins mode for an annotated protein set, or transcriptome mode for transcript FASTA. Record whether a protein set contains all isoforms or one representative per gene.
2. Use the closest appropriate dataset supported by the documented taxonomy. List the installed release's datasets. For a comparison across multiple arthropod lineages, use a shared appropriate lineage for the comparable run, and report any finer lineage-specific runs separately. Record the exact dataset name and release, its marker count, and the predictor or pipeline used. Auto-lineage can help investigate an uncertain assignment, but retain the selected lineage and check it against the independent identification.
3. Retain the input accession and version, or its checksum when local. Run different resources into uniquely named output directories. If you use a downloaded dataset for an offline run, record its source, version, and which directory was used.

## Example

This example uses the BUSCO 6.1.0 CLI and a previously obtained lineage dataset. Replace the paths and choose a thread count suitable for your environment.

```sh
busco --version
busco --list-datasets
lineage_dir=/path/to/downloaded-lineage-dataset
busco --in assembly.fa --out specimen-genome --mode genome \
  --lineage_dataset "$lineage_dir" --cpu 4 --offline
busco --in representative-proteins.faa --out specimen-proteins --mode proteins \
  --lineage_dataset "$lineage_dir" --cpu 4 --offline
```

## Read the results

| Summary | Interpretation and follow-up |
| --- | --- |
| **C**, complete | Includes **S** (single-copy) and **D** (duplicated). Inspect marker-level reports if duplication is unexpected. Compare the assembly representation, retained alternate haplotypes, isoform policy, and biological copy-number evidence before attributing a cause. |
| **F**, fragmented | A partial hit. Check assembly gaps, disrupted annotations, and borderline matches in the full results. |
| **M**, missing | A marker was undetected in this mode and dataset. Confirm input, lineage, prediction settings, and taxonomic context before proposing loss. |
| **n**, total markers | Report it with the release and mode. Comparison across different lineages or dataset releases changes the marker set. |

Keep the text or JSON summary, full marker table, input identity, command, and log. For example, `C:95.0%[S:90.0%,D:5.0%],F:2.0%,M:3.0%,n:1000` describes 950 complete markers, including 50 called duplicated. The percentages are synthetic. A lower protein-mode score than a genome-mode score is a reason to check annotation representation and model choices. Include the other quality checks in your [[assembly assessment|Assess-an-arthropod-genome-assembly]].

## Citations

- Cite this page as [i5k Methodology Observatory, *Assess completeness with BUSCO*](https://github.com/molikd/i5k_methodology_observatory/wiki/Assess-completeness-with-BUSCO).
- [BUSCO documentation and citation guide](https://busco.ezlab.org/)
- [BUSCO 6.1.0 user guide](https://busco.ezlab.org/busco_userguide.html)
- [Tegenfeldt et al. (2025). *OrthoDB and BUSCO update: annotation of orthologs with wider sampling of genomes*.](https://doi.org/10.1093/nar/gkae987)
