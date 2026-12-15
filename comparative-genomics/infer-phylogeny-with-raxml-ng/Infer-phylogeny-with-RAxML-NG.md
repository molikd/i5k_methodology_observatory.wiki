# Infer a phylogeny with RAxML-NG

RAxML-NG estimates maximum-likelihood trees from an aligned set of homologous sequences. The [Exelixis Lab RAxML page](https://cme.h-its.org/exelixis/web/software/raxml/) also documents RAxML v8. The example below uses the distinct `raxml-ng` executable and its command syntax.

## Prepare the alignment

1. Define one comparable biological unit per tip. Resolve sample aliases, duplicate taxon labels, and orthology before alignment. For a species tree, document how you dealt with paralogs, isoforms, partial proteins, and locus occupancy.
2. For a homologous locus, create a multiple sequence alignment using a tool appropriate to the data, such as MAFFT. Review aligned regions, length, gaps, and unexpected samples. For a concatenated dataset, retain the locus-to-column map and any partition file. Decide whether concatenation or a method that models interlocus disagreement suits the question.
3. Choose a substitution model appropriate to the character type and analysis. The nucleotide model below is for a training alignment containing variable and invariant columns. SNP-only or otherwise ascertained alignments need appropriate ascertainment treatment. Protein alignments need protein models.

## Training example

Use a DNA multiple sequence alignment from the [RAxML-NG tutorial](https://codeberg.org/amkozlov/raxml-ng/wiki/Tutorial) or a vetted local alignment saved as `aligned-dna.fa`. Record the installed version, run in a fresh directory, and use unique prefixes.

```sh
raxml-ng --version
raxml-ng --check --msa aligned-dna.fa --model GTR+G --prefix arthropod-check
raxml-ng --all --msa aligned-dna.fa --model GTR+G --prefix arthropod-ml \
  --seed 514 --threads 2 --bs-trees 200
```

The fixed bootstrap count is a teaching choice. Review support stability or use the release's documented convergence procedure for a research run. Keep the log, ML tree, bootstrap trees, and support-labelled tree. Check that every expected tip appears exactly once and inspect logs before interpreting output. Root the tree for presentation only with defensible outgroup evidence or a stated alternative rooting choice.

## Interpret disagreements

Branch support describes stability under the selected data, model, and resampling scheme. Investigate strongly conflicting topologies using alignment quality, taxon sampling, orthology, model and partition choices, and gene-tree disagreement. If excluding a low-occupancy taxon materially changes a clade, report both runs and the reason for keeping or excluding that taxon. A supported single-gene tree can still disagree with the species history.

## Citations

- Cite this page as [i5k Methodology Observatory, *Infer a phylogeny with RAxML-NG*](https://github.com/molikd/i5k_methodology_observatory/wiki/Infer-phylogeny-with-RAxML-NG).
- [Exelixis Lab, RAxML v8 documentation](https://cme.h-its.org/exelixis/web/software/raxml/)
- [RAxML-NG README and command examples](https://github.com/amkozlov/raxml-ng)
- [RAxML-NG hands-on tutorial](https://codeberg.org/amkozlov/raxml-ng/wiki/Tutorial)
- [Kozlov et al. (2019). *RAxML-NG: a fast, scalable and user-friendly tool for maximum likelihood phylogenetic inference*.](https://doi.org/10.1093/bioinformatics/btz305)
- [MAFFT v7 documentation](https://mafft.cbrc.jp/alignment/software/)
