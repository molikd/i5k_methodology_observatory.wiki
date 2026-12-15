---
name: reconcile-variant-identifiers
description: Harmonize arthropod population genomics variant records by matching assembly, contig, alleles, normalization, and verified RefSNP placements.
license: MPL-2.0
---

# Reconcile arthropod variant identifiers

Read the [companion tutorial](Reconcile-arthropod-variant-identifiers.md). Confirm assembly accession.version, coordinate conventions, FASTA and contig IDs. Compare normalized placement and alleles; verify registry or lift-over evidence rather than assuming name equality. Return the crosswalk and counts for matched, ambiguous, unmapped and uninvestigated records. Preserve source identifiers and document unmappable or strain-specific variants.

## Citations

- Cite this skill as [i5k Methodology Observatory, *Reconcile arthropod variant identifiers (Agent Skill)*](https://github.com/molikd/i5k_methodology_observatory/blob/main/wiki/comparative-genomics/reconcile-variant-identifiers/SKILL.md).
- [Companion wiki guide](https://github.com/molikd/i5k_methodology_observatory/wiki/Reconcile-arthropod-variant-identifiers)
- [Tello-Ruiz et al. (2026). *Adoption of Standard Reference SNP Identifiers in Agricultural Genomics for Interoperability and Data Reuse*.](https://doi.org/10.1038/s41597-026-07208-0)
- [NCBI documentation on RefSNP merges](https://www.ncbi.nlm.nih.gov/books/NBK573473/)
- [BCFtools manual and normalization documentation](https://www.htslib.org/doc/bcftools.html)
- [Tvedte et al. (2026). *Toward standardization in arthropod and biodiversity genome projects*.](https://doi.org/10.1093/genetics/iyag172)
