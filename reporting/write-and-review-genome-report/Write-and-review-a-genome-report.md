# Write and review a genome report

Use this tutorial to write or review a short paper announcing an assembly. Begin with the intended journal's current instructions, a versioned assembly, a provenance record, the analysis history, and the release manifest. Select claims that the evidence supports and that fit the article type.

## Draft from evidence

| Section | Questions to answer |
| --- | --- |
| Metadata | What organism and material were used? How do readers identify the sequenced individual or pool and locate voucher evidence? Which ethics, collection, or sharing statements apply? |
| Methods | How were data generated, assembled, and curated? Which software, versions, modes, workflow revisions, and consequential parameters allow a reader to reconstruct the work? |
| Metrics | What evidence describes the assembly's size, contiguity, completeness, consensus accuracy, and placement? Which checks were inapplicable or could not be performed? |
| Data and annotation | Where can readers get the reads, exact assembly, annotation if produced, workflows, and appropriate supporting records? Do the cited releases refer to each other correctly? |

Report screening and curation decisions that affect the release, and describe annotation methods and availability when annotation is part of the report. Include separate metric evidence for each haplotype if reported separately. Use the journal's instructions to decide which material goes in the article or supplement.

## Review the report

1. Open the paper, manifests, and supporting records. For each consequential claim, identify the underlying evidence and how the value was obtained. Check published identifiers and revision suffixes against the records.
2. Compare metric definitions and units across the text, tables, and public record. Verify that annotation assessments and genome assembly assessments are labeled with their respective modes and releases.
3. Note missing, inconsistent, or unverified evidence with an actionable question. Give the author a location and explain what claim the evidence would support. Use the applicable editorial policy for judgments about readiness.
4. If using a reviewer pair, one reviewer can assemble the evidence table and the other can check consequential interpretations and unresolved disagreements. Record which checks were performed.

## Practice with a claim

The manuscript says “98% complete” and cites a BUSCO summary for the predicted proteins. Ask the authors to label it as a protein-mode assessment of the annotation, state the lineage and version, and supply assembly-specific evidence for any claim about assembly completeness.

This tutorial adapts the categories and review recommendations of [Halfon et al. (2026), including their supplementary checklist](https://doi.org/10.1093/gbe/evag258), with lifecycle context from [Tvedte et al. (2026)](https://doi.org/10.1093/genetics/iyag172).

## Example review record

A data availability sentence links to assembly version 2, but the GFF3 files and quoted metrics describe version 1. Record both identifiers and ask the authors to confirm which assembly is the report's subject, then align the manuscript, annotation coordinates, and metric evidence. Treat the discrepancy as unresolved until the linked files and manuscript agree.

## Citations

- Cite this page as [i5k Methodology Observatory, *Write and review a genome report*](https://github.com/molikd/i5k_methodology_observatory/wiki/Write-and-review-a-genome-report).
- [Halfon et al. (2026). *How to Write (and Review) a Genome Report*. Genome Biology and Evolution 18(10), evag258.](https://doi.org/10.1093/gbe/evag258)
- [Tvedte et al. (2026). *Toward standardization in arthropod and biodiversity genome projects*. Genetics 234(1), iyag172.](https://doi.org/10.1093/genetics/iyag172)
