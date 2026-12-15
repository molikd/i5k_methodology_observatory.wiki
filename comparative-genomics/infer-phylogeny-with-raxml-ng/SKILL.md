---
name: infer-phylogeny-with-raxml-ng
description: Infer and evaluate a maximum-likelihood phylogeny from a curated arthropod alignment using RAxML-NG, recording model, root choice, and branch support.
license: MPL-2.0
---

# Infer a phylogeny with RAxML-NG

Read the [companion tutorial](Infer-phylogeny-with-RAxML-NG.md) before starting.

- Confirm the question, taxa, character type, alignment provenance, and model or partition plan. Resolve sample labels and suspect orthology before asking RAxML-NG to estimate a tree.
- Run the input check before inference. Record model, partitions, seed, version, run prefix, support calculation, and rooting decision. Preserve the exact alignment and per-locus provenance.
- Return the ML tree and support tree paths, tip checks, failed or excluded loci, and conclusions that depend on model or taxon choices. Treat discordant loci as evidence to assess, especially if proposing a species tree.

## Citations

- Cite this skill as [i5k Methodology Observatory, *Infer a phylogeny with RAxML-NG (Agent Skill)*](https://github.com/molikd/i5k_methodology_observatory/blob/main/wiki/comparative-genomics/infer-phylogeny-with-raxml-ng/SKILL.md).
- [Companion wiki guide](https://github.com/molikd/i5k_methodology_observatory/wiki/Infer-phylogeny-with-RAxML-NG)
- [Exelixis Lab, RAxML v8 documentation](https://cme.h-its.org/exelixis/web/software/raxml/)
- [RAxML-NG README and command examples](https://github.com/amkozlov/raxml-ng)
- [RAxML-NG hands-on tutorial](https://codeberg.org/amkozlov/raxml-ng/wiki/Tutorial)
- [Kozlov et al. (2019). *RAxML-NG: a fast, scalable and user-friendly tool for maximum likelihood phylogenetic inference*.](https://doi.org/10.1093/bioinformatics/btz305)
- [MAFFT v7 documentation](https://mafft.cbrc.jp/alignment/software/)
