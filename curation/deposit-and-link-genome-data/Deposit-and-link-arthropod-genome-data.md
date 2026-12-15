# Deposit and link arthropod genome data

Use this tutorial when preparing a release or checking a published accession list. Start with specimen and analysis records, the expected assembly and annotation files, and the responsible depositor's intended release status.

## Build and check the release manifest

1. **List related records.** Create rows for the project, sample or pool, raw read runs, assembly accession with version, annotation release if produced, and workflow or code release. Add links for vouchers and other supporting files where they are shareable. For each row record its identifier, version, upstream record, availability, and evidence.
2. **Check repository requirements.** Coordinate submission of raw reads and assembly sequence with an INSDC partner and document where the annotation will be obtainable. Record alternate repositories for materials that need them, such as workflows or repeat libraries. Keep identifiers from different archives or data products distinct.
3. **Reconcile links.** Resolve the accessions and compare taxonomy, sample and project links, read-to-sample mapping, assembly version, and annotation coordinate reference. Check the annotation's sequence identifiers and bounds against the exact FASTA it claims to annotate. Metadata and checksum validation are additional evidence when FAIR BioHeaders are supplied.
4. **Check access.** Record which entries are public, reserved or embargoed, unavailable, or unverified. Record the date checked. For a public release, confirm access from an appropriate public view. For embargoed work, follow the repository and journal's approved review-access process.
5. **Use the manifest in the manuscript.** Compare the manuscript data availability statement with the release manifest and make mismatches visible to the depositor. Preserve accessions with their version suffixes when they have them and record the workflow revision or DOI.

## Practice with a version mismatch

The manifest lists a synthetic assembly label `ASM-EXAMPLE.2`, and the annotation record identifies `ASM-EXAMPLE.1`. Even if several sequence IDs match, record the annotation as referring to the older release. Ask the depositor to confirm the intended pairing and record the evidence before releasing the manifest.

## Citations

- Cite this page as [i5k Methodology Observatory, *Deposit and link arthropod genome data*](https://github.com/molikd/i5k_methodology_observatory/wiki/Deposit-and-link-arthropod-genome-data).
- [Tvedte et al. (2026). *Toward standardization in arthropod and biodiversity genome projects*. Genetics 234(1), iyag172.](https://doi.org/10.1093/genetics/iyag172)
- [Halfon et al. (2026). *How to Write (and Review) a Genome Report*. Genome Biology and Evolution 18(10), evag258.](https://doi.org/10.1093/gbe/evag258)
- [FAIR BioHeaders usage guide](https://fhref.org/guide/)
