# Name an arthropod genome assembly

The assembly name is a short label for a specific assembled resource. Publish it alongside the archive's accession.version, source specimen and sample identifiers, and any distinct annotation release. Cannon et al. propose a human-readable scheme that can coexist with repository identifiers. Apply the scheme with the project or repository's requirements and preserve established identifiers for released data.

## Compose the name

| Part | What it identifies | Check before using it |
| --- | --- | --- |
| Taxon or registered identifier | The organism and, for identifiers such as ToLID, potentially the numbered specimen | Look up the existing value where the project uses the registry. Do not invent a registered identifier or treat a shorthand as a formal taxonomic determination. |
| Sample or stock short name | A traceable individual, line, stock, colony, or other documented material source | Pick a short unambiguous label without spaces. Resolve it to public sample or voucher evidence when available. Record pools explicitly and keep restricted collecting details in approved records. |
| Sequencing or assembly group | The responsible project, group, or consortium | Use the stable project abbreviation and check that the proposed name distinguishes the resource from other releases. |
| Assembly version | The generation of the assembled sequence | Record a significant reassembly or sequence update in the release history. Keep annotation-only release numbers separate from assembly versioning. |
| Optional qualifier | A distinction such as a phased haplotype or organellar product | Use only when it clarifies an otherwise ambiguous release. Document its meaning and use it consistently. |

Join fields with periods as in the proposed scheme. Check the target archive's naming constraints before release. The pattern `TAXON.S07.ArthroLab.1.Hap1` illustrates the fields only; `TAXON` is a placeholder. A second phased product from the same release could end in `.Hap2` if those are the project's documented labels. If only the annotation changes, retain the assembly name and assign the new annotation a distinct release label.

## Reconcile a release

1. Make a crosswalk with the assembly name, archive accession.version, sample or pool, voucher where available, assembly group, version, qualifying details, annotations, and older aliases.
2. Look up named records in the relevant repository and inspect links among the assembly, source material, annotation coordinates, and genomics files. An archive accession and a project release number can follow different rules.
3. Put the project label in the correct archive and FAIR BioHeaders fields. Record separately which values are assigned by the archive. Use the versioned assembly identity in the manuscript and file manifest.
4. Keep earlier names as aliases or a documented crosswalk. If the specimen changes, check whether the project needs a new source name rather than an increment to the existing assembly label. Never retrospectively imply that two specimens or datasets are the same.

See [[Package genome files with FAIR BioHeaders|Package-genome-files-with-FAIR-BioHeaders]] and [[Deposit and link arthropod genome data|Deposit-and-link-arthropod-genome-data]] for the release handoff.

## Citations

- Cite this page as [i5k Methodology Observatory, *Name an arthropod genome assembly*](https://github.com/molikd/i5k_methodology_observatory/wiki/Name-an-arthropod-genome-assembly).
- [Cannon et al. (2025). *Guidelines for gene and genome assembly nomenclature*. Genetics 229(3), iyaf006.](https://doi.org/10.1093/genetics/iyaf006)
- [Wellcome Sanger Institute Tree of Life Identifiers registry](https://id.tol.sanger.ac.uk/)
- [Tvedte et al. (2026). *Toward standardization in arthropod and biodiversity genome projects*.](https://doi.org/10.1093/genetics/iyag172)
- [Halfon et al. (2026). *How to Write (and Review) a Genome Report*.](https://doi.org/10.1093/gbe/evag258)
- [FAIR BioHeaders FHR schema reference](https://fhref.org/specifications/fhr/)
- [NCBI Genome Submission guide](https://submit.ncbi.nlm.nih.gov/about/genome/)
