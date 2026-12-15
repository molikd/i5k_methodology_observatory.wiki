# Run nf-core/genomeassembler

Use this tutorial to organize an assembly run for a reference genome with existing long-read data. It uses the published **2.0.1** release and Nextflow with a Docker profile. The pipeline accepts PacBio HiFi or Oxford Nanopore reads and is intended for haploid or unphased assemblies. If the intended release requires phased haplotypes, choose a workflow that supports that representation.

## Check your environment

With Nextflow and an approved container runtime available, run the release's test profile in a disposable working directory. It retrieves the published test inputs and software. Use the runtime or site profile supported at your compute site.

```sh
nextflow run nf-core/genomeassembler -r 2.0.1 \
  -profile test,docker --outdir ./genomeassembler-test
```

Confirm that the workflow exits successfully and produces its test report. Record the Nextflow version, pipeline revision, and profile. See the [release documentation](https://nf-co.re/genomeassembler/2.0.1/) for setup.

## Prepare a project run

1. Confirm the sample-to-reads mapping, the read technology, and the strategy appropriate for the dataset. Review any assembly, scaffolding, or QC options you intend to override against the [2.0.1 usage](https://nf-co.re/genomeassembler/2.0.1/docs/usage) and [parameter documentation](https://nf-co.re/genomeassembler/2.0.1/parameters).
2. Create a samplesheet using the documented columns. For example, a single HiFi library can be described by the following header and row. Replace the illustrative ID and the path before running.

   ```csv
   sample,hifireads
   DemoArthropod,/path/to/DemoArthropod.hifi.fastq.gz
   ```

   Use the documented `ontreads` column for an ONT dataset. Confirm these files are readable on the actual compute workers.
3. Run from the working directory with an unused output path and the configured container runtime. Save non-default pipeline parameters with the release record.

   ```sh
   nextflow run nf-core/genomeassembler -r 2.0.1 \
     -profile docker --input ./samplesheet.csv --outdir ./assembly-results
   ```
4. Review the job status and the published files using the [release output guide](https://nf-co.re/genomeassembler/2.0.1/docs/output). Record the exact FASTA, samplesheet, workflow revision, options, and logs. Compare the QC evidence using [[Assess an arthropod genome assembly|Assess-an-arthropod-genome-assembly]] before selecting an assembly for curation or release.

Credit the [nf-core/genomeassembler project and its version-specific documentation](https://nf-co.re/genomeassembler/2.0.1/) when reporting the workflow.

## Document the run environment

Use a versioned samplesheet and an explicit parameters file for settings you need to reproduce. When appropriate, save an execution report and trace with Nextflow's `-with-report` and `-with-trace` flags. Keep worker paths and private configuration values out of public examples. The same pinned release can be run against different data or with different overrides; preserve the actual values used.

## Citations

- Cite this page as [i5k Methodology Observatory, *Run nf-core/genomeassembler*](https://github.com/molikd/i5k_methodology_observatory/wiki/Run-nf-core-genomeassembler).
- [nf-core/genomeassembler 2.0.1 release documentation](https://nf-co.re/genomeassembler/2.0.1/)
- [nf-core/genomeassembler 2.0.1 usage](https://nf-co.re/genomeassembler/2.0.1/docs/usage)
- [nf-core/genomeassembler 2.0.1 parameters](https://nf-co.re/genomeassembler/2.0.1/parameters)
- [nf-core/genomeassembler 2.0.1 outputs](https://nf-co.re/genomeassembler/2.0.1/docs/output)
- [Nextflow training, managing executions and reports](https://training.nextflow.io/latest/nextflow_run/03_manage_executions/)
