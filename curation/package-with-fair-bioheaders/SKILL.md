---
name: package-with-fair-bioheaders
description: Choose an FH* header and use FAIR BioHeaders to record provenance and verify file-bound metadata for a reference genome or related resource.
license: MPL-2.0
---

# Package genome files with FAIR BioHeaders

Choose an FH* header and use FAIR BioHeaders to record provenance and verify file-bound metadata for a reference genome or related resource.

Read the [complete tutorial](Package-genome-files-with-FAIR-BioHeaders.md) for the steps, a worked example, the checks, and source credit. Confirm the relevant project or resource version and what evidence is available before starting. Use recorded sources for observed values and mark gaps explicitly.

Return the chosen type, exact schema and tool versions, output paths, and what each check established. Never synthesize missing production metadata or overwrite source files.

## Establish provenance and verify the result

- Choose FHR for assemblies, FHT for transcript sets, FHP for protein sets, and FHGFF3 for GFF3 annotations. Confirm tool support for the cited contract and serialization.
- Use an evidence-backed resource version, authorship, and taxonomy. Keep the canonical file intact, write outputs to fresh paths, and retain a metadata-bearing original when creating a plain working copy.
- Treat conformance, byte verification, relationship checks, and biological assessment as distinct results. An unsupported schema needs a compatible toolkit or explicit resolution with the data provider.

The tutorial applies the [FAIR BioHeaders guide](https://fhref.org/guide/) and the provenance approach in [Wright et al. (2024)](https://doi.org/10.1093/bib/bbae122).

## Separate five checks in the handoff

Record whether the header parsed, validated against the cited schema, matched its own file bytes, linked to a verified parent, and passed any independent content checks. A valid header alone does not validate GFF3 features, taxonomic assignment, or assembly quality. Do not rewrite a valid older schema reference merely to match the current release. Capture an unsupported tool, schema, or representation as an actionable compatibility issue.

## Citations

- Cite this skill as [i5k Methodology Observatory, *Package genome files with FAIR BioHeaders (Agent Skill)*](https://github.com/molikd/i5k_methodology_observatory/blob/main/wiki/curation/package-with-fair-bioheaders/SKILL.md).
- [Companion wiki guide](https://github.com/molikd/i5k_methodology_observatory/wiki/Package-genome-files-with-FAIR-BioHeaders)
- [Wright et al. (2024). *FAIR Header Reference genome: a TRUSTworthy standard*. Briefings in Bioinformatics 25(3), bbae122.](https://doi.org/10.1093/bib/bbae122)
- [FAIR BioHeaders specifications and tools](https://fhref.org/)
- [FAIR BioHeaders FHR schema reference](https://fhref.org/specifications/fhr/)
- [FAIR BioHeaders usage guide](https://fhref.org/guide/)
- [FAIR BioHeaders release archives and citation guidance](https://fhref.org/resources/)
