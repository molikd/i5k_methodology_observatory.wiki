---
name: design-arthropod-genomics-project
description: Design an evidence-rich arthropod project that connects comparative genomics, phylogenetics, and population genomics, with tools, tutorial exercises, and validation checkpoints.
license: MPL-2.0
---

# Design an arthropod comparative genomics project

Read the [companion tutorial](Design-an-arthropod-comparative-genomics-project.md) before starting.

1. Build a design matrix with rows for claims and columns for independent units, comparator, input release, method, plausible confounders, and evidence required. Include both longitudinal and spatial replication when the question requires them.
2. Separate sample and gene-set quality checks from downstream inference. Choose a consistent proteome policy and orthology checks across species. For trees, preserve locus provenance and examine discordance. For population estimates, preserve callable denominators and the distinction between missing and invariant data.
3. Provide a small practice exercise for each requested track, with exact input and expected output. Only run tool commands on authorized inputs. Mark which experiments ran and which were checked against documentation.
4. Return a design, minimum viable fallback, list of validated releases, and a manifest of expected publication outputs. Avoid extrapolating a result beyond the population, lineage, or taxon sampling that supports it.

## Citations

- Cite this skill as [i5k Methodology Observatory, *Design an arthropod comparative genomics project (Agent Skill)*](https://github.com/molikd/i5k_methodology_observatory/blob/main/wiki/comparative-genomics/design-arthropod-genomics-project/SKILL.md).
- [Companion wiki guide](https://github.com/molikd/i5k_methodology_observatory/wiki/Design-an-arthropod-comparative-genomics-project)
- [Tvedte et al. (2026). *Toward standardization in arthropod and biodiversity genome projects*.](https://doi.org/10.1093/genetics/iyag172)
- [Lawniczak et al. (2025). *Best-practice guidance for Earth BioGenome Project sample collection and processing*.](https://doi.org/10.1093/gigascience/giaf041)
- [BUSCO 6.1.0 user guide](https://busco.ezlab.org/busco_userguide.html)
- [Emms and Kelly (2019). *OrthoFinder: phylogenetic orthology inference for comparative genomics*.](https://doi.org/10.1186/s13059-019-1832-y)
- [OrthoFinder tutorials](https://orthofinder.github.io/OrthoFinder/tutorial/)
- [RAxML-NG hands-on tutorial](https://codeberg.org/amkozlov/raxml-ng/wiki/Tutorial)
- [BCFtools manual](https://www.htslib.org/doc/bcftools.html)
- [PLINK 2.0 population stratification and PCA documentation](https://www.cog-genomics.org/plink/2.0/strat)
- [pixy documentation](https://pixy.readthedocs.io/en/latest/)
- [Korneliussen et al. (2014). *ANGSD: Analysis of Next Generation Sequencing Data*.](https://pubmed.ncbi.nlm.nih.gov/25420514/)
- [Poynton et al. (2018). *The Toxicogenome of Hyalella azteca: A Model for Sediment Ecotoxicology and Evolutionary Toxicology*.](https://doi.org/10.1021/acs.est.8b00837)
- [Poelchau et al. (2016). *Agricultural applications of insect ecological genomics*.](https://doi.org/10.1016/j.cois.2015.12.002)
