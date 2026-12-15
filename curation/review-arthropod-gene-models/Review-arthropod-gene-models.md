# Review arthropod gene models

The i5k Workspace@NAL paper describes shared visualization and community curation. Apply that model to a specific release: work from the same assembly and annotation as the evidence tracks. Use a viewer with the appropriate evidence to investigate a model before suggesting edits.

1. Record the assembly accession.version, annotation release, sequence ID, coordinates, strand, and gene and transcript IDs. Open the corresponding locus in a browser. Confirm that the evidence tracks use the same coordinate system, genome build, and aliases.
2. Inspect transcript or protein evidence, neighboring models, and gaps. For a proposed split or merge, consider whether the observations support one structure, several plausible structures, or an assembly problem. Identify which tissue or stage an RNA track represents if this affects interpretation.
3. Save the proposed change in a reviewable patch or curation record with supporting evidence, reviewer, and the proposed action. Keep old-to-new identifiers for renamed, merged, and split features. If evidence is insufficient, flag the model for review rather than force a structural edit.
4. Validate the exported GFF3 with the matching FASTA, using a GFF3 validator such as the i5k GFF3 Toolkit and following the version-specific help. Examine sequence ID and bounds checks, feature hierarchy, and CDS phase as applicable. Format checks and biological review answer different questions.
5. Release an annotation revision with the matching assembly identity, a change log, a crosswalk where needed, and a link to the supporting evidence.

**Practice:** A proposed gene merge is supported by one long protein alignment, but two nearby transcripts have nonoverlapping and well-supported splice junctions. Record both possibilities and their evidence. Preserve the original model while a curator checks the coordinate system, tissue context, and assembly continuity.

## Citations

- Cite this page as [i5k Methodology Observatory, *Review arthropod gene models*](https://github.com/molikd/i5k_methodology_observatory/wiki/Review-arthropod-gene-models).
- [Poelchau et al. (2015). *The i5k Workspace@NAL—enabling genomic data access, visualization and curation of arthropod genomes*.](https://doi.org/10.1093/nar/gku983)
- [Sequence Ontology GFF3 specification](https://github.com/The-Sequence-Ontology/Specifications/blob/master/gff3.md)
- [Saha et al. (2022). *Recommendations for extending the GFF3 specification for improved interoperability of genomic data*. Preprint.](https://arxiv.org/abs/2202.07782)
- [i5k GFF3 Toolkit format and gene-model checks](https://github.com/NAL-i5K/GFF3toolkit/blob/master/docs/Detection-of-GFF3-format-errors.md)
- [Cannon et al. (2025). *Guidelines for gene and genome assembly nomenclature*. Genetics 229(3), iyaf006.](https://doi.org/10.1093/genetics/iyaf006)
