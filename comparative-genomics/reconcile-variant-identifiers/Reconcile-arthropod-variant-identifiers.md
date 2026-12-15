# Reconcile arthropod variant identifiers

An rs identifier can help connect variant records across resources where RefSNP coverage exists. Match a variant by resolved reference placement and alleles as well as by identifier. Arthropod studies may have limited registry coverage, so retain usable assembly-specific identities for records that cannot be matched.

1. Record each dataset's assembly accession.version, contig dictionary, coordinate convention, and the exact reference FASTA. Match identifiers and reference alleles before comparison.
2. On the same reference, make a normalized comparison copy using an appropriate method, such as `bcftools norm` with its reference input and a documented policy for multiallelic records. When projects use different assemblies, use an explicit coordinate mapping and verify the reference allele at the target; retain failed or ambiguous mappings.
3. Check existing registered IDs against the appropriate placement and alleles. Record a confirmed merge or alias from the registry rather than assuming the first rs ID ever encountered is current. Do not silently overwrite verified source IDs.
4. Export a crosswalk with input identifiers, source reference, normalized allele and position, target placement if applicable, registry and local IDs, match state, and provenance. Keep “no verified placement” distinct from “not investigated.”
5. Quantify representation and mapping losses before using the harmonized dataset for population comparisons. Missing or unmapped records are not evidence that variants were absent biologically.

**Practice:** A reported rs ID maps to the expected region but the alternate allele is different in one dataset. Preserve both source records, examine placement and notation, and leave the mapping unresolved until the alleles can be reconciled.

## Citations

- Cite this page as [i5k Methodology Observatory, *Reconcile arthropod variant identifiers*](https://github.com/molikd/i5k_methodology_observatory/wiki/Reconcile-arthropod-variant-identifiers).
- [Tello-Ruiz et al. (2026). *Adoption of Standard Reference SNP Identifiers in Agricultural Genomics for Interoperability and Data Reuse*.](https://doi.org/10.1038/s41597-026-07208-0)
- [NCBI documentation on RefSNP merges](https://www.ncbi.nlm.nih.gov/books/NBK573473/)
- [BCFtools manual and normalization documentation](https://www.htslib.org/doc/bcftools.html)
- [Tvedte et al. (2026). *Toward standardization in arthropod and biodiversity genome projects*.](https://doi.org/10.1093/genetics/iyag172)
