---
name: curation
description: Plan curation and release checks for arthropod genome files, including identity, documented decisions, provenance metadata, and accession reconciliation.
license: MPL-2.0
---

# Curation

Keep original assemblies and evidence before modifying a release. Record what each flagged sequence represents, what evidence informed a change, and who reviewed uncertain classifications. Reconcile coordinate references and sequence identifiers before publishing annotations. Use file-bound provenance and archive records to link the release products, and specify what each validation establishes.

Read the [topic guide](Curation.md) for context. Return a curation log, release-specific evidence, and a list of unresolved issues that affect distribution or interpretation.

## Specific skills

- [Package genome files with FAIR BioHeaders](package-with-fair-bioheaders/SKILL.md)
- [Deposit and link arthropod genome data](deposit-and-link-genome-data/SKILL.md)
- [Name an arthropod genome assembly](name-arthropod-genome-assembly/SKILL.md)
- [Review arthropod gene models](review-arthropod-gene-models/SKILL.md)
- [Reconcile mitochondrial and nuclear records](reconcile-mitochondrial-and-nuclear-records/SKILL.md)

## Keep an auditable release decision log

Give each curation action a versioned input, sequence or feature ID, supporting evidence, decision, and reviewer. Resolve flagged sequences against the release's scope before deciding what to retain or represent separately. Record coordinates mapped to the right assembly, inspect release identifiers after changes, and carry the decisions into the notes and manifest.

## Citations

- Cite this skill as [i5k Methodology Observatory, *Curation (Agent Skill)*](https://github.com/molikd/i5k_methodology_observatory/blob/main/wiki/curation/SKILL.md).
- [Companion wiki guide](https://github.com/molikd/i5k_methodology_observatory/wiki/Curation)
- [Halfon et al. (2026). *How to Write (and Review) a Genome Report*. Genome Biology and Evolution 18(10), evag258.](https://doi.org/10.1093/gbe/evag258)
- [Tvedte et al. (2026). *Toward standardization in arthropod and biodiversity genome projects*. Genetics 234(1), iyag172.](https://doi.org/10.1093/genetics/iyag172)
- [Rhie et al. (2020), Merqury](https://doi.org/10.1186/s13059-020-02134-9)
- [FAIR BioHeaders usage and verification guide](https://fhref.org/guide/)
