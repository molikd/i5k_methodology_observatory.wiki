---
name: assembly
description: Choose an assembly and quality-assessment approach for arthropod reference genomes based on available data and intended use.
license: MPL-2.0
---

# Assembly

Start with the reference's intended use, the read types and sample relationships, and the representation you need, such as a primary assembly or phased haplotypes. Check whether the workflow supports that representation. Preserve the inputs, pipeline revision, parameters, and assembly outputs. Use complementary quality measures and record which evidence is available for each version.

Read the [topic guide](Assembly.md) for context. Return the planned or observed assembly representation, input evidence, workflow revision, and checks that support the intended use.

## Specific skills

- [Run nf-core/genomeassembler](run-nf-core-genomeassembler/SKILL.md)
- [Assess an arthropod genome assembly](assess-arthropod-genome-assembly/SKILL.md)
- [Assess completeness with BUSCO](assess-completeness-with-busco/SKILL.md)
- [Review and edit Hi-C contact maps](curate-hic-contact-maps/SKILL.md)

## Compare candidates before selecting a release

Match the analysis to the representation: primary assembly, haplotypes, or a combined sequence set. Use the same definitions for cross-candidate metrics and record which metrics reflect each sequence set. Review [[BUSCO|Assess-completeness-with-BUSCO]] together with independent contiguity, k-mer, and curation evidence. Give an acceptance decision specific to the downstream task.

## Citations

- Cite this skill as [i5k Methodology Observatory, *Assembly (Agent Skill)*](https://github.com/molikd/i5k_methodology_observatory/blob/main/wiki/assembly/SKILL.md).
- [Companion wiki guide](https://github.com/molikd/i5k_methodology_observatory/wiki/Assembly)
- [Tvedte et al. (2026). *Toward standardization in arthropod and biodiversity genome projects*. Genetics 234(1), iyag172.](https://doi.org/10.1093/genetics/iyag172)
- [BUSCO 6.1.0 user guide](https://busco.ezlab.org/busco_userguide.html)
- [Rhie et al. (2020), Merqury](https://doi.org/10.1186/s13059-020-02134-9)
