# Comparative, evolutionary, and population genomics

Start with the scale of the question. Across-species orthology, evolutionary relationships, and within-species variation often use the same reference resources but require different inputs and independent units.

| Question | Relevant units | Start with |
| --- | --- | --- |
| How do gene families differ across species? | Species and comparable versioned gene sets | An orthology tutorial and evidence that differences survive annotation and occupancy checks |
| How are taxa related? | Taxa and homologous loci | An alignment, justified model, and support and sensitivity checks |
| How does genetic variation differ among sites or dates? | Individuals from independently sampled populations or events | A sampling plan, comparable genotype evidence, and a denominator or callability plan |

Plan how to handle missing data, reference bias, and incompatible assemblies or annotations before analysis. Use [[Sampling]] to document independent units and [[Assembly]] to assess the reference resources. When inferring structure or ecological differences, retain covariates and alternative explanations such as geography, season, kinship, or sequence coverage.

## Tutorials

- [[Design an arthropod comparative genomics project|Design-an-arthropod-comparative-genomics-project]]
- [[Infer a phylogeny with RAxML-NG|Infer-phylogeny-with-RAxML-NG]]
- [[Evaluate arthropod gene-family change|Evaluate-arthropod-gene-family-change]]
- [[Reconcile arthropod variant identifiers|Reconcile-arthropod-variant-identifiers]]

## Citations

- Cite this page as [i5k Methodology Observatory, *Comparative, evolutionary, and population genomics*](https://github.com/molikd/i5k_methodology_observatory/wiki/Comparative-genomics).
- [Tvedte et al. (2026). *Toward standardization in arthropod and biodiversity genome projects*.](https://doi.org/10.1093/genetics/iyag172)
- [Lawniczak et al. (2025). *Best-practice guidance for Earth BioGenome Project sample collection and processing*.](https://doi.org/10.1093/gigascience/giaf041)
- [Emms and Kelly (2019). *OrthoFinder: phylogenetic orthology inference for comparative genomics*.](https://doi.org/10.1186/s13059-019-1832-y)
- [Kozlov et al. (2019). *RAxML-NG: a fast, scalable and user-friendly tool for maximum likelihood phylogenetic inference*.](https://doi.org/10.1093/bioinformatics/btz305)
- [pixy documentation](https://pixy.readthedocs.io/en/latest/)
