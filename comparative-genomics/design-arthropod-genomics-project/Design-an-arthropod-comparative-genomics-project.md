# Design an arthropod comparative genomics project

An ideal project starts with the biological comparison, a sampling design that makes it identifiable, and a plan to publish the evidence needed to reproduce it. Use these tracks independently or combine them when the study has data at all three scales. Budget for repeat sampling, annotation review, and curation alongside analysis.

## A worked design

Imagine studying divergence in a fictional freshwater amphipod group. For comparison across species, assemble a set of versioned proteomes from focal species, close relatives, and an independently justified outgroup. Within the focal species, plan comparable visits to multiple sites per habitat across multiple years, with independent individuals and linked environmental records. Avoid sampling all high-elevation sites in one year and all low-elevation sites in another. The freshwater amphipod resource from Poynton et al. and Poelchau et al.'s ecological genomics review offer examples of connecting reference resources to biological and environmental questions. If resources allow, collect associated phenotype or community measurements tied to the same specimen or sampling event and make the relationship explicit in the manifest.

| Track | Expected inputs | Practice exercise and deliverables |
| --- | --- | --- |
| **Comparative genomics** | Named, versioned proteomes with a consistent representative isoform policy, annotation provenance, and comparable QC | Use the OrthoFinder tutorial dataset to learn input preparation and inspect orthogroup membership and gene counts. Compare completeness using [[BUSCO|Assess-completeness-with-BUSCO]]. Return an input manifest, orthogroup counts, selected alignments or gene trees, and evidence for any proposed family difference. Check divergent annotation quality, isoforms, and fragmented models before claiming expansion or loss. |
| **Evolution and phylogeny** | Vetted orthologous loci, taxon manifest, alignments, occupancy summary, and defensible outgroup | Follow the [[RAxML-NG tutorial|Infer-phylogeny-with-RAxML-NG]] on an aligned locus. Then plan a multilocus analysis: retain per-locus trees and masks and compare results from alternate occupancy thresholds or taxon sets. If tree discordance is a core question, choose a method that accounts for differences among gene histories. Return alignments, locus metadata, trees, support, and sensitivity results. |
| **Population genomics** | Same-release reference and aligned libraries or an inspectable genotype dataset, plus independently sampled individuals tied to sites and events | Use BCFtools to compare VCF sample IDs with the manifest and inspect missingness. For a suitable hard-called, filtered diploid SNP dataset, follow PLINK 2's population-structure tutorial to estimate PCA on a defined, linkage-pruned panel. For low-depth genotype likelihood analysis, consult ANGSD. For per-site nucleotide diversity or divergence, use a method such as pixy with the callable denominator and appropriate invariant records. Return masks, filtered data or a reconstruction recipe, sample exclusions, plots, and assumptions. |

## Start with small, checkable exercises

**Compare two orthogroups.** On the OrthoFinder training output, pick one with one gene per taxon and one with apparent extra copies. Trace each identifier to the corresponding annotation release. If the apparent expansion comes from alternate isoforms, fix the representative rule and compare again. Preserve the rule and both counts.

**Challenge one tree result.** Choose a node relevant to your question. Compare its support and placement using a fuller set of loci and a set passing a stricter occupancy rule. Record tip and locus counts. Describe whether differences could be driven by the changed data before interpreting them as biology.

**Check the population data before PCA.** With a tutorial VCF, start with these read-only inspections:

```sh
bcftools query -l training.vcf.gz
bcftools stats training.vcf.gz > training.vcf.stats
```

Reconcile those identifiers and summary statistics with the manifest. Plot or tabulate missingness and depth by site, year, batch, and sequencing platform. Review relatedness and diploidy assumptions before selecting sites for PCA. Check chromosome naming and relevant ploidy or sex chromosome handling for your arthropod rather than assuming a human default. An exploratory PCA cannot by itself separate habitat effects from geography, relatedness, or sequencing batch. Keep the QC filters for PCA separate from the callable-site definition for diversity comparisons.

## Define what to release

Publish accession and version links for the reference, annotations, and permissions-cleared reads or genotype data. Record sample and locus exclusions, file checksums, masks and coordinates, parameter files, software or container versions, seeds, and code. Include a sample manifest that maps each public identifier to approved context, with restricted locations or other sensitive collecting information handled by the custodian. Use [[Curation]] and [[Reporting]] to reconcile files and evidence. If coverage or sample design cannot answer a track, release a clearly defined reference or descriptive baseline and state the smaller claim.

## Citations

- Cite this page as [i5k Methodology Observatory, *Design an arthropod comparative genomics project*](https://github.com/molikd/i5k_methodology_observatory/wiki/Design-an-arthropod-comparative-genomics-project).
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
