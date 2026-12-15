---
name: run-nf-core-genomeassembler
description: Plan, run, and document a version-pinned nf-core/genomeassembler workflow for an arthropod genome with existing HiFi or ONT reads.
license: MPL-2.0
---

# Run nf-core/genomeassembler

Read the [tutorial](Run-nf-core-genomeassembler.md) for the pinned release, test profile, samplesheet, and output checks. Confirm that the desired assembly representation is supported, that reads map to the intended specimen, and that the runtime and data location are appropriate for the project. Use the approved environment and record the exact release and parameters.

If a run is authorized, start with the test profile, then use a fresh output path for the project run. Return the outputs, versions, QC evidence, and any failed or unrun steps. Use the [assembly assessment skill](../assess-arthropod-genome-assembly/SKILL.md) for release interpretation.

## Check readiness and make the run reproducible

Verify that sample IDs, read types, and intended assembly representation agree, and that workers can read input paths. Treat the pipeline's bundled test as an environment check. Capture the Nextflow and pipeline versions, parameters, definition of compared sample groups, executor and container profile, and output directory. For failed or resumed work, inspect logs and task traces and record changes to parameters or inputs.

## Citations

- Cite this skill as [i5k Methodology Observatory, *Run nf-core/genomeassembler (Agent Skill)*](https://github.com/molikd/i5k_methodology_observatory/blob/main/wiki/assembly/run-nf-core-genomeassembler/SKILL.md).
- [Companion wiki guide](https://github.com/molikd/i5k_methodology_observatory/wiki/Run-nf-core-genomeassembler)
- [nf-core/genomeassembler 2.0.1 release documentation](https://nf-co.re/genomeassembler/2.0.1/)
- [nf-core/genomeassembler 2.0.1 usage](https://nf-co.re/genomeassembler/2.0.1/docs/usage)
- [nf-core/genomeassembler 2.0.1 parameters](https://nf-co.re/genomeassembler/2.0.1/parameters)
- [nf-core/genomeassembler 2.0.1 outputs](https://nf-co.re/genomeassembler/2.0.1/docs/output)
- [Nextflow training, managing executions and reports](https://training.nextflow.io/latest/nextflow_run/03_manage_executions/)
