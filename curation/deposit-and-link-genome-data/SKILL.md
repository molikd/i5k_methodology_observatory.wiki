---
name: deposit-and-link-genome-data
description: Prepare and verify a release manifest connecting arthropod samples, reads, assemblies, annotations, workflows, and publications.
license: MPL-2.0
---

# Deposit and link arthropod genome data

Prepare and verify a release manifest connecting arthropod samples, reads, assemblies, annotations, workflows, and publications.

Read the [complete tutorial](Deposit-and-link-arthropod-genome-data.md) for the steps, a worked example, the checks, and source credit. Confirm the relevant project or resource version and what evidence is available before starting. Use recorded sources for observed values and mark gaps explicitly.

Return the release manifest and discrepancies, including what you resolved and when. Surface mismatched releases and leave private or unresolved records clearly labeled.

## Reconcile the release

- Trace samples through read runs to the exact assembly accession and version. For each annotation, identify the coordinate reference and annotation release separately.
- Verify identifiers, cross-references, and availability using source records. A reserved accession can identify a submission whose files are still unavailable to public readers.
- Compare the records with filenames, headers, and the manuscript. Confirm the annotation's sequence IDs and bounds using the intended reference before reporting a match.

See [Tvedte et al. (2026)](https://doi.org/10.1093/genetics/iyag172) for access and deposition gaps and [Halfon et al. (2026)](https://doi.org/10.1093/gbe/evag258) for reporting expectations.

## Maintain a release ledger

Assign separate rows to project, BioSample, run, assembly accession.version, annotation release, and workflow artifacts. For each record, distinguish intended linkage, archive-verified linkage, access status, and the date checked. Revisit deferred or embargoed release checks and report records for which you have only depositor evidence.

## Find a reuse and deposition venue

Use AgBioDatabase Finder to identify candidate specialist repositories for data types that need a community home. Confirm the repository's scope, submission requirements, identifier policy, release status, and preservation expectations at the repository itself. Record both the archive accession and specialist links where applicable.

## Citations

- Cite this skill as [i5k Methodology Observatory, *Deposit and link arthropod genome data (Agent Skill)*](https://github.com/molikd/i5k_methodology_observatory/blob/main/wiki/curation/deposit-and-link-genome-data/SKILL.md).
- [Companion wiki guide](https://github.com/molikd/i5k_methodology_observatory/wiki/Deposit-and-link-arthropod-genome-data)
- [Tvedte et al. (2026). *Toward standardization in arthropod and biodiversity genome projects*. Genetics 234(1), iyag172.](https://doi.org/10.1093/genetics/iyag172)
- [Halfon et al. (2026). *How to Write (and Review) a Genome Report*. Genome Biology and Evolution 18(10), evag258.](https://doi.org/10.1093/gbe/evag258)
- [FAIR BioHeaders usage guide](https://fhref.org/guide/)
- [NCBI genome submission and linked project and sample records](https://submit.ncbi.nlm.nih.gov/about/genome/)
- [Cabugos et al. (2025). *AgBioDatabase Finder*.](https://doi.org/10.17912/micropub.biology.001896)
- [Marrano et al. (2026). *The future is FAIR: a community framework for enhanced data management and data sharing*.](https://doi.org/10.1093/database/baag058)
