---
name: assess-arthropod-genome-assembly
description: Interpret and reconcile contiguity, completeness, base quality, chromosome placement, and contamination evidence for a versioned insect or other arthropod genome assembly.
license: MPL-2.0
---

# Assess an arthropod genome assembly

Interpret and reconcile contiguity, completeness, base quality, chromosome placement, and contamination evidence for a versioned insect or other arthropod genome assembly.

Read the [complete tutorial](Assess-an-arthropod-genome-assembly.md) for the steps, a worked example, the checks, and source credit. Confirm the relevant project or resource version and what evidence is available before starting. Use recorded sources for observed values and mark gaps explicitly.

Return a release-specific evidence table and a short interpretation tied to the intended use. Preserve metric definitions and leave unavailable checks unassessed.

## Interpret the checks

- Confirm exactly which assembly and sequence set each metric measures. Primary sequences and alternate haplotypes can produce different denominators.
- Use complementary evidence. Contiguity summarizes sequence lengths, completeness estimates representation of modeled or sampled content, and consensus QV estimates base accuracy. A decision about fitness for use requires their context.
- Treat sequence flags as evidence for review. Preserve the screened release and document the rationale for any reclassification or removal.

See [Tvedte et al. (2026)](https://doi.org/10.1093/genetics/iyag172) for standardization gaps and [Halfon et al. (2026)](https://doi.org/10.1093/gbe/evag258) for reporting and review.
