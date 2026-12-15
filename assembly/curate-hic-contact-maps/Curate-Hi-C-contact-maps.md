# Review and edit Hi-C contact maps

Use this tutorial after an arthropod assembly or scaffolding run to group related contigs for inspection, propose a small set of apparent splits and joins, and apply the edits you approve. The bundled [Python tool](https://github.com/molikd/i5k_methodology_observatory/blob/main/wiki/assembly/curate-hic-contact-maps/scripts/curate_hic.py) writes before-and-after maps, a coordinate crosswalk, an AGP component layout, an optional edited FASTA, and a receipt. Keep the source assembly and contact data read-only.

## Choose a workflow

| Approach | When it fits | What informs this tutorial |
| --- | --- | --- |
| Shhquis.jl / otb | You want to see likely neighboring contigs closer together before manual curation. | Use contact evidence to reorder the presentation first. A strong contact component or orientation hypothesis is a review aid. |
| YaHS or SALSA2 | You still need de novo scaffolding or extensive assembly correction. | YaHS scores links in scaffolding graphs; SALSA2 uses physical coverage and, when available, assembly graph evidence. The bundled split score uses nearby binned contacts as a review heuristic. It does not implement either scaffolder. |
| HapHiC or paired-haplotype curation | Allele assignment and phased assembly structure are central to the question. | A strong contact can reflect homologous or ambiguous sequence. Preserve haplotype labels and review both sets of evidence before editing. |
| TreeVal with PretextView or Juicebox | You need detailed map inspection alongside alignment, telomere, coverage, or other evidence. | Review the original and proposed layout in a full-featured viewer. Use independent evidence to evaluate repeats, gaps, inversions, and questionable placements. |

## Prepare input maps

Start with a **raw, symmetric-upper map on the exact source contig or scaffold FASTA**. Use unique axis IDs, one common bin width with an optionally shorter terminal bin, and no skipped bins. Use contact data with documented mapping quality, duplicate handling, and other library filters. If the map is on a different scaffold release, remap or rebuild it against the intended input first. Avoid mixing separately processed libraries or haplotype maps in one undifferentiated input.

Python 3.10 or later runs the bundled tool with its standard library. For a Cooler file, select one `.cool` group or one explicit resolution of an `.mcool` file and export the raw data. For example:

```sh
cooler info input.cool
cooler dump -t bins -c chrom,start,end input.cool > input.bins.bed
cooler dump -t pixels -c bin1_id,bin2_id,count input.cool > input.pixels.tsv
```

The bin table is headerless BED3 (`contig, start, end`), zero-based and half-open. The pixels are headerless COO triples (`bin1_id, bin2_id, count`), with zero-based IDs in ascending pair order and one positive integer count per stored pair. Keep zeros implicit and export the stored upper triangle once. The tool rejects lower-triangle rows, duplicate or unsorted pairs, and noninteger counts. For a map already in another format, convert it to that raw binned representation or rebuild it from mapped pairs. Keep balanced matrices for visual checks, and use raw counts as the script input.

## Score and preview

Run from the skill directory. Keep the output locations separate for each iteration.

```sh
revision=$(git rev-parse HEAD)
python3 scripts/curate_hic.py suggest \
  --bins input.bins.bed --pixels input.pixels.tsv --out scan \
  --source-revision "$revision"
python3 scripts/curate_hic.py apply \
  --bins input.bins.bed --pixels input.pixels.tsv \
  --layout scan/preview.layout.tsv --out view \
  --review-note 'Reordered display for review' --source-revision "$revision"
```

- **Preview:** `preview.layout.tsv` places reciprocal, well-supported end pairs together, turning their supported ends inward. It keeps each input sequence as a separate object. The remaining contigs are kept and ordered by length with the matched groups. This is weaker evidence than a chromosome assignment. The two PNGs are ordinal-bin, log-scaled overviews with a shared intensity scale. Use the detailed map for fine decisions.
- **Splits:** A candidate weak boundary has fewer nearby cross-boundary contacts than two neighboring boundaries, measured with the same short bin-distance band. Each flank must pass a raw-support minimum. Nearby candidates are grouped and the lowest ratio becomes the proposed bin boundary. The candidate interval in the table summarizes competing weak boundaries, not a statistical confidence interval.
- **Joins:** Only end windows with sufficient local cis support compete. Intercontig counts are scaled by the geometric mean of that support. Both ends must rank one another first, beat competing supported ends by a margin, and draw support from multiple bins per end. A substantial competing link with weak local support also blocks a proposal. The tool withholds chains involving several joins on a contig and withholds joins involving contigs with a split signal. A partial terminal bin is omitted from end scoring but its contacts remain in the map.
- **Starting thresholds:** The defaults are three bins per window, at least 30 raw contacts for required support, a maximum across-to-weaker-flank ratio of 0.15 for splits, and a minimum threefold lead over the next join score. Treat these as conservative screening heuristics to check on your map, not calibrated thresholds or probabilities. Record other resolutions and settings used. Bins are held in memory with sparse end-support summaries; use a coarser screening resolution or narrower analysis set if high-resolution maps exceed available memory. Keep out-of-scope sequences in the full assembly and record the scope of any subset.

## Review and apply a layout

1. Inspect the original and reordered maps at comparable scales. Flag uncertain ends with diffuse signal, off-diagonal blocks consistent with repeats or haplotypes, and thin or low-information diagonals. Review strong discontinuities at another resolution. If available, check long-read alignments, coverage, assembly graphs, or related-species synteny. A drop at a centromere, repeat, assembly gap, or mappability boundary can look like a split. Proximity alone is insufficient to establish orientation, linkage, or a base-level breakpoint.
2. Treat `proposed.layout.tsv` as an editable draft. Copy it to a reviewed file and restore any unapproved split, gap, or orientation. A row is `object, source, start, end, orientation, gap_before`. Rows define output order. Endpoints must be existing bin boundaries. Split a source by placing its exact, nonoverlapping intervals into separate objects; join by listing consecutive pieces in the same object with a 100-bp unknown gap before every piece after the first. Use `-` for reverse complement. Every source base must appear exactly once. A break inside a bin needs finer rebinning or a rebuild from mapped pairs. Joining produces a scaffold with Ns, not a gapless consensus.
3. Apply the reviewed file to a new output directory. Supply FASTA only when you want the candidate assembly written. For any join whose linkage or gap convention requires a different treatment, use a suitable assembly editor or AGP workflow and independently validate the result.

```sh
cp scan/proposed.layout.tsv reviewed.layout.tsv
# Review and edit reviewed.layout.tsv before running the next command.
python3 scripts/curate_hic.py apply \
  --bins input.bins.bed --pixels input.pixels.tsv \
  --layout reviewed.layout.tsv --fasta source.fasta --out curated \
  --review-note 'Reviewed candidates against the original map and project evidence' \
  --source-revision "$revision"
```

The transformation preserves the exact old bin intervals and reassigns each old contact to its new bin IDs; one empty bin represents each scaffold gap. The result may have variable bin widths even when the original map was fixed-bin. To browse this map with Cooler, sort the COO rows numerically by their two IDs and load them with the emitted BED intervals:

```sh
LC_ALL=C sort -k1,1n -k2,2n curated/pixels.tsv > curated/pixels.sorted.tsv
cooler load -f coo curated/bins.bed curated/pixels.sorted.tsv curated/preview.cool
```

This is a projection of the input contacts onto the new layout. Remap the Hi-C pairs to the edited FASTA to build a new release-quality map with the chosen bins and recalculated weights. Compare the final contact map with the draft and run the relevant [[assembly assessment|Assess-an-arthropod-genome-assembly]]. Review the AGP and FASTA against your archive's constraints. If the FASTA was omitted, the AGP is a layout preview.

## Practice and record the result

The bundled case uses invented sequences. With `--window 2`, it should propose one split at 600 bp, one reversed partner in a two-piece scaffold, and no edit for the orphan. Run it from the skill directory:

```sh
python3 examples/make_demo.py demo
python3 scripts/curate_hic.py suggest \
  --bins demo/bins.bed --pixels demo/pixels.tsv --window 2 --out demo-scan
python3 scripts/curate_hic.py apply \
  --bins demo/bins.bed --pixels demo/pixels.tsv --layout demo-scan/proposed.layout.tsv \
  --fasta demo/contigs.fasta --out demo-edit --review-note 'Synthetic exercise'
python3 -m unittest discover -s tests -v
```

For a release, cite the exact source repository commit and archive the reviewed layout, candidate and rejection notes, original resource identifiers and filtering steps, settings and receipts, AGP, FASTA and checksums, and remapped contact evidence. The receipt records the script and input SHA-256 hashes, accepted output hashes, counts, and run settings. Store any reviewer or sensitive project details only in the approved record. Use the publication's data statement to point readers to the version of the code and the layout actually applied.

## Citations

- Cite this page as [i5k Methodology Observatory, *Review and edit Hi-C contact maps*](https://github.com/molikd/i5k_methodology_observatory/wiki/Curate-Hi-C-contact-maps). Use the exact source commit for the [code and tests](https://github.com/molikd/i5k_methodology_observatory/tree/main/wiki/assembly/curate-hic-contact-maps).
- [Molik et al. (2024). *otb: an automated HiC/HiFi pipeline assembles the Prosapia bicincta Genome*. G3 14(8), jkae129.](https://doi.org/10.1093/g3journal/jkae129)
- [Molik. Shhquis.jl source and usage.](https://github.com/molikd/Shhquis.jl) [Archived initial release.](https://doi.org/10.5281/zenodo.6315237)
- [Zhou et al. (2023). *YaHS: yet another Hi-C scaffolding tool*.](https://doi.org/10.1093/bioinformatics/btac808)
- [Ghurye et al. (2019). *Integrating Hi-C links with assembly graphs for chromosome-scale assembly* (SALSA2).](https://doi.org/10.1371/journal.pcbi.1007273)
- [HapHiC workflow and contact map documentation](https://github.com/zengxiaofei/HapHiC)
- [TreeVal curation evidence workflows](https://pipelines.tol.sanger.ac.uk/treeval) and [Sanger rapid curation map interpretation guide](https://gitlab.com/wtsi-grit/rapid-curation/-/blob/main/Interpreting_Hi-C_Maps_guide.pdf)
- [Cooler CLI reference](https://cooler.readthedocs.io/en/latest/cli.html) and [NCBI AGP v2.1 specification](https://www.ncbi.nlm.nih.gov/genbank/genome_agp_specification/)
