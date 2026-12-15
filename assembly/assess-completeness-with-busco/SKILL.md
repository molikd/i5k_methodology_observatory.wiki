---
name: assess-completeness-with-busco
description: Assess expected gene content in an arthropod assembly, transcriptome, or annotated protein set using an appropriate BUSCO mode and lineage dataset.
license: MPL-2.0
---

# Assess completeness with BUSCO

Read the [companion tutorial](Assess-completeness-with-BUSCO.md) before starting.

- Determine input type, taxon, release, and intended comparison. Choose an appropriate lineage and record its version and marker count. Treat differences in mode, predictor, or lineage as limits on comparison.
- Interpret completeness and copy-status together. Investigate unexpected duplication with full tables, assembly representation, and annotation isoform policy. Preserve missing-marker calls as observations until independent evidence supports a biological explanation.
- Return the summary, lineage, mode, input release, output paths, and follow-up checks. State whether you ran BUSCO or interpreted existing outputs. Use the [assembly assessment skill](../assess-arthropod-genome-assembly/SKILL.md) for the full QC decision.

## Citations

- Cite this skill as [i5k Methodology Observatory, *Assess completeness with BUSCO (Agent Skill)*](https://github.com/molikd/i5k_methodology_observatory/blob/main/wiki/assembly/assess-completeness-with-busco/SKILL.md).
- [Companion wiki guide](https://github.com/molikd/i5k_methodology_observatory/wiki/Assess-completeness-with-BUSCO)
- [BUSCO documentation and citation guide](https://busco.ezlab.org/)
- [BUSCO 6.1.0 user guide](https://busco.ezlab.org/busco_userguide.html)
- [Tegenfeldt et al. (2025). *OrthoDB and BUSCO update: annotation of orthologs with wider sampling of genomes*.](https://doi.org/10.1093/nar/gkae987)
