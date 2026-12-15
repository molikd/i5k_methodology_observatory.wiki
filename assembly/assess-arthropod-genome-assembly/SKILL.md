---
name: assess-arthropod-genome-assembly
description: Interpret and reconcile contiguity, completeness, base quality, chromosome placement, and contamination evidence for a versioned arthropod genome assembly.
license: MPL-2.0
---

# Assess an arthropod genome assembly

Interpret and reconcile contiguity, completeness, base quality, chromosome placement, and contamination evidence for a versioned arthropod genome assembly.

Read the [complete tutorial](Assess-an-arthropod-genome-assembly.md) for the steps, a worked example, the checks, and source credit. Confirm the relevant project or resource version and what evidence is available before starting. Use recorded sources for observed values and mark gaps explicitly.

Return a release-specific evidence table and a short interpretation tied to the intended use. Preserve metric definitions and leave unavailable checks unassessed.

## Interpret the checks

- Confirm exactly which assembly and sequence set each metric measures. Primary sequences and alternate haplotypes can produce different denominators.
- Use complementary evidence. Contiguity summarizes sequence lengths, completeness estimates representation of modeled or sampled content, and consensus QV estimates base accuracy. A decision about fitness for use requires their context.
- Treat sequence flags as evidence for review. Preserve the screened release and document the rationale for any reclassification or removal.

See [Tvedte et al. (2026)](https://doi.org/10.1093/genetics/iyag172) for standardization gaps and [Halfon et al. (2026)](https://doi.org/10.1093/gbe/evag258) for reporting and review.

## Separate different kinds of quality evidence

Use BUSCO for marker recovery and read-based k-mer assessments such as Merqury for consensus accuracy or k-mer completeness when suitable read evidence exists. Record inputs and assumptions for each. If two reports disagree, check sequence set, ploidy or haplotypes, and output version before choosing a number. Document the limitation if the underlying evidence is unavailable.

## Citations

- Cite this skill as [i5k Methodology Observatory, *Assess an arthropod genome assembly (Agent Skill)*](https://github.com/molikd/i5k_methodology_observatory/blob/main/wiki/assembly/assess-arthropod-genome-assembly/SKILL.md).
- [Companion wiki guide](https://github.com/molikd/i5k_methodology_observatory/wiki/Assess-an-arthropod-genome-assembly)
- [Tvedte et al. (2026). *Toward standardization in arthropod and biodiversity genome projects*. Genetics 234(1), iyag172.](https://doi.org/10.1093/genetics/iyag172)
- [Halfon et al. (2026). *How to Write (and Review) a Genome Report*. Genome Biology and Evolution 18(10), evag258.](https://doi.org/10.1093/gbe/evag258)
- [BUSCO user guide](https://busco.ezlab.org/busco_userguide.html)
- [Rhie et al. (2020), Merqury](https://doi.org/10.1186/s13059-020-02134-9)
