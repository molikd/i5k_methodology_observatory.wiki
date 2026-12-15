---
name: curate-hic-contact-maps
description: Reorder arthropod Hi-C contact maps for review, propose conservative contig splits and gap-separated joins, and apply approved edits with a reproducible AGP, FASTA, and contact map.
license: MPL-2.0
---

# Review and edit Hi-C contact maps

Read the [tutorial](Curate-Hi-C-contact-maps.md) for input formats, the bundled synthetic example, and review criteria. Use [the bundled code](scripts/curate_hic.py) on approved arthropod assembly inputs.

1. Identify the exact contig FASTA and the matching raw contig-axis contact map. Confirm bin resolution, sequence IDs, haplotype convention, and read mapping filters. Export the stored upper triangle once. Keep the input map and FASTA read-only.
2. Run `suggest` and apply only the preview layout to compare the input and reordered view while retaining separate objects. The scanner scores local weak boundaries and reciprocal end links; it does not infer chromosome count or assemble base-level overlaps.
3. Present candidate split intervals and join ends with the counts, thresholds, competing signals, and relevant evidence. Compare the original and projected maps at suitable resolutions. Have the project curator adjudicate uncertain joins or splits and decide which orientation and linkage evidence is defensible.
4. Apply the reviewed layout to a new location only when authorized. A split is restricted to existing bin boundaries. A join creates a gap-separated scaffold. Preserve all source bases once, the edit and old-to-new bin crosswalk, and the receipt.
5. Return the reviewer decisions, applied layout, code revision, CLI settings, preview maps, AGP, optional FASTA, and next validation checks. Remap the contacts to the candidate assembly and compare independent evidence before a final release.

## Citations

- Cite this skill as [i5k Methodology Observatory, *Review and edit Hi-C contact maps (Agent Skill)*](https://github.com/molikd/i5k_methodology_observatory/blob/main/wiki/assembly/curate-hic-contact-maps/SKILL.md).
- [Companion wiki guide](https://github.com/molikd/i5k_methodology_observatory/wiki/Curate-Hi-C-contact-maps)
- [Molik et al. (2024). *otb: an automated HiC/HiFi pipeline assembles the Prosapia bicincta Genome*.](https://doi.org/10.1093/g3journal/jkae129)
- [Shhquis.jl archived initial release](https://doi.org/10.5281/zenodo.6315237) and [source](https://github.com/molikd/Shhquis.jl)
- [Zhou et al. (2023), YaHS](https://doi.org/10.1093/bioinformatics/btac808)
- [Ghurye et al. (2019), SALSA2](https://doi.org/10.1371/journal.pcbi.1007273)
- [HapHiC](https://github.com/zengxiaofei/HapHiC) and [TreeVal](https://pipelines.tol.sanger.ac.uk/treeval)
- [Cooler CLI reference](https://cooler.readthedocs.io/en/latest/cli.html) and [NCBI AGP v2.1 specification](https://www.ncbi.nlm.nih.gov/genbank/genome_agp_specification/)
