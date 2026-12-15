# Package genome files with FAIR BioHeaders

Use this tutorial to keep provenance with a file. Start by establishing which resource it represents, who produced it, the correct resource version, and the authoritative metadata. Confirm the selected toolkit supports both the contract and representation you intend to use.

| Resource | FAIR BioHeaders type |
| --- | --- |
| Reference assembly in FASTA or GFA | FHR |
| Transcript sequences in FASTA | FHT |
| Protein sequences in FASTA | FHP |
| Annotation in GFF3 | FHGFF3 |

For related resources, record parent links where the contract supports them and you have evidence for them. Check that the supplied parent is the exact assembly release. A parent checksum verifies file identity. The project provenance and feature checks establish whether the files belong together biologically.

## Work through a synthetic FASTA example

Use a new scratch directory with Python 3.9 or later. This exercise uses the published `fair-bioheaders` 0.13.1 workflow for FHR 2.1 and the shared v0.8.0 schema. For another version, confirm the command options, schema citation, and supported operations in the release documentation.

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install 'fair-bioheaders==0.13.1'
printf '>toy-contig\nGCTATACG\n' > toy.fasta
```

This eight-base string is invented for the exercise. The *Tribolium castaneum* taxon fields demonstrate metadata entry and are not a claim about the string's origin. Use evidenced values for a real assembly, keeping the producer and metadata author roles distinct.

```sh
bioheaders metadata --genome 'Synthetic beetle teaching record' \
  --taxon-name 'Tribolium castaneum' --taxon-id 7070 --version '0.1' \
  --metadata-author 'Training metadata author' --assembly-author 'Training assembly author' \
  --date-created 2026-12-15 --masking not-masked --stats-from toy.fasta -o toy.yaml
bioheaders combine toy.yaml toy.fasta -o toy.fhr.fasta
bioheaders verify toy.fhr.fasta
```

The metadata step writes a record and basic statistics. The combine step adds the embedded header and computes the file-bound checksum. Require successful verification before using the result and record the tool and schema versions. The FHR checksum uses SHA-512/256 as specified by FAIR BioHeaders. Keep it distinct from any Git object hash or separately computed transfer checksum.

For software requiring plain FASTA, create a new working copy. Preserve the metadata-bearing original and the relationship between the copies.

```sh
bioheaders strip toy.fhr.fasta toy.stripped.fasta
cmp toy.fasta toy.stripped.fasta
```

A successful comparison establishes byte equality for these two plain files. Schema conformance, file integrity, source assertions, annotation feature validity, and assembly quality are separate checks. If the header or payload changes, regenerate the file-bound header and verify the new output. If required metadata is missing, obtain it from its source before creating a production header.

Record the data accession/version, FH* type and schema citation, toolkit version, output filenames, and validation result. Cite [Wright et al. (2024)](https://doi.org/10.1093/bib/bbae122) and the [relevant specification and tool release](https://fhref.org/resources/). The command sequence follows the [FAIR BioHeaders usage guide](https://fhref.org/guide/); see the [FHR reference](https://fhref.org/specifications/fhr/) for field semantics.

## Review a changed release

When the sequence or embedded metadata changes, identify the new file version and generate the header and checksum from supported tooling. Verify the new artifact against its cited schema. If a downstream program needs a stripped copy, preserve the metadata-bearing file and record the relationship to the working copy. For annotation, also verify feature coordinates and reported parent sequence identities with separate checks.

## Citations

- Cite this page as [i5k Methodology Observatory, *Package genome files with FAIR BioHeaders*](https://github.com/molikd/i5k_methodology_observatory/wiki/Package-genome-files-with-FAIR-BioHeaders).
- [Wright et al. (2024). *FAIR Header Reference genome: a TRUSTworthy standard*. Briefings in Bioinformatics 25(3), bbae122.](https://doi.org/10.1093/bib/bbae122)
- [FAIR BioHeaders specifications and tools](https://fhref.org/)
- [FAIR BioHeaders FHR schema reference](https://fhref.org/specifications/fhr/)
- [FAIR BioHeaders usage guide](https://fhref.org/guide/)
- [FAIR BioHeaders release archives and citation guidance](https://fhref.org/resources/)
