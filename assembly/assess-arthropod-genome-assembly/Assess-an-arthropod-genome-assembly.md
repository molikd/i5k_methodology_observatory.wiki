# Assess an arthropod genome assembly

Use this tutorial to decide whether evidence supports a stated use or a manuscript claim. Collect the exact FASTA or accession and version, the sequence report, the QC outputs, and any curation log. Identify whether the reported assembly represents a primary sequence set, phased haplotypes, or a combined set.

## Assemble an evidence table

| Evidence | What to record |
| --- | --- |
| Size and contiguity | Assembly span, contig and scaffold counts and N50 values as applicable, units, and the sequence set included. For NG50, record the reference size used. |
| Completeness | Genome-mode BUSCO or equivalent results with tool, version, and lineage where applicable. Record the full category breakdown and report read-based k-mer completeness separately if available. |
| Base accuracy | Quality value (QV), tool and version, and source of the trusted reads or k-mers that support the estimate. |
| Chromosome placement | Bases placed, the denominator used, the resulting percentage, and the evidence for placement. Record how unplaced, organellar, and alternate sequences are represented. |
| Curation and contamination screening | Screening report and database version when applicable, flagged records and their disposition, manual joins or splits, and the evidence supporting decisions. |

1. Tie every metric to the release and sequence set it measures. For a release comparison, recompute with comparable definitions where possible or state the limits of the comparison.
2. Interpret metrics together. A larger N50 can accompany errors or duplicate sequence. BUSCO duplication can warrant investigation in the context of ploidy, haplotype representation, and lineage selection. Determine what would change the intended downstream use.
3. Review flags with the team before reclassifying a record. Document the evidence behind retaining, separating, or withholding a sequence. Record sex chromosome or telomere claims only where the project provides supporting evidence.
4. Summarize what was measured, what remains unassessed, and which claims the evidence supports. Compare against the applicable project standards for this assembly type.

## Practice with two releases

A draft reports 90 Mb placed across 100 Mb of primary assembly. A revised report gives 92 Mb placed but uses 115 Mb as the denominator because it includes alternate sequence. The quoted percentages are 90% and 80%. Reconcile the underlying sequence sets before inferring a change in placement. For a manuscript, state the denominator alongside the percentage.

## Reconcile orthogonal checks

A reference can have high conserved gene recovery and still show problems with base accuracy or multi-copy sequence. Document the sequence set and read evidence behind each result. For a comparison of primary and combined haplotype sets, use matched metrics or explicitly distinguish the groups. Consult [[Assess completeness with BUSCO|Assess-completeness-with-BUSCO]] for marker interpretation and Merqury for the logic of read-based k-mer assessments.

## Citations

- Cite this page as [i5k Methodology Observatory, *Assess an arthropod genome assembly*](https://github.com/molikd/i5k_methodology_observatory/wiki/Assess-an-arthropod-genome-assembly).
- [Tvedte et al. (2026). *Toward standardization in arthropod and biodiversity genome projects*. Genetics 234(1), iyag172.](https://doi.org/10.1093/genetics/iyag172)
- [Halfon et al. (2026). *How to Write (and Review) a Genome Report*. Genome Biology and Evolution 18(10), evag258.](https://doi.org/10.1093/gbe/evag258)
- [BUSCO user guide](https://busco.ezlab.org/busco_userguide.html)
- [Rhie et al. (2020), Merqury](https://doi.org/10.1186/s13059-020-02134-9)
