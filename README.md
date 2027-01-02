# TOBIAS

TOBIAS scores footprints in ATAC-seq data and infers transcription factor binding.

TOBIAS is developed by the [TOBIAS project](https://github.com/loosolab/TOBIAS). [TAFFISH](https://taffish.com) maintains this package and its container images.

> If you find TAFFISH useful in your research, please [cite our paper](https://doi.org/10.1093/bioinformatics/btag825).

**TAFFISH Tool** · `tobias` · `0.17.5-r1`

📖 **Documentation** — Find installation instructions and package help on [TAFFISH Hub](https://taffish.github.io/en/apps/tobias/0.17.5-r1/).\
📦 **Container images** — Available on [Docker Hub](https://hub.docker.com/r/taffish/tobias) and [GHCR](https://github.com/taffish/tobias/pkgs/container/tobias).

**[Installation](#installation) · [Quick Start](#quick-start) · [Usage](#usage) · [Inputs and Outputs](#inputs-and-outputs) · [Technical Details](#technical-details) · [Citation](#license-and-citation)**

## What's Included

TOBIAS 0.17.5 provides `TOBIAS` for ATAC-seq bias correction, footprint scoring, motif analysis and plots. Name `filter_important_factors.py` or `cluster_sites_by_overlap.py` after the launcher for the separate filtering and clustering helpers.

- **Subcommand limits** — `ClusterMotifs` cannot run because gimmemotifs is absent. `FilterFragments` supports its default mode but rejects explicit mode values.
- **Downloads** — The `DownloadData` subcommand accesses upstream S3 resources over the network.

## Installation

New to TAFFISH? [Install TAFFISH](https://github.com/taffish/taffish-docs/blob/main/en/quick-start.en.md#install-taffish) and prepare a supported container backend first.

Container platforms: `linux/amd64`, `linux/arm64`.

```sh
taf update
taf install tobias 0.17.5-r1
```

## Quick Start

Supply a corrected signal track at `01_atacorrect/sample_corrected.bw` and matching `peaks.bed` regions.

```sh
taf-tobias-v0.17.5-r1 TOBIAS ScoreBigwig  --signal 01_atacorrect/sample_corrected.bw  --regions peaks.bed  --output 02_footprints.bw  --cores 8
```

Inspect the score track `02_footprints.bw` in a genome browser.

## Usage

### Install and Inspect

Install the app from the TAFFISH Hub and inspect its wrapper metadata:

```sh
taf install tobias
taf-tobias --help
taf-tobias --version
```

Show upstream TOBIAS help, identity, or subcommand help:

```sh
taf-tobias -- --help
taf-tobias -- --version
taf-tobias TOBIAS ATACorrect --help
taf-tobias TOBIAS BINDetect --help
```

`taf-tobias --help` is TAFFISH app help, while `taf-tobias -- --help` reaches
the default upstream `TOBIAS` executable.

### Core ATAC-seq Footprinting Workflow

TOBIAS normally uses three main stages. Paths must be visible to the container,
so run from a directory containing the inputs and write outputs below it.

1. Correct Tn5 sequence bias in an indexed BAM:

   ```sh
   taf-tobias TOBIAS ATACorrect \
     --bam sample.bam \
     --genome genome.fa \
     --peaks peaks.bed \
     --outdir 01_atacorrect \
     --cores 8
   ```

2. Calculate footprint scores from the corrected signal:

   ```sh
   taf-tobias TOBIAS ScoreBigwig \
     --signal 01_atacorrect/sample_corrected.bw \
     --regions peaks.bed \
     --output 02_footprints.bw \
     --cores 8
   ```

3. Detect motif-associated binding from one or more condition signals:

   ```sh
   taf-tobias TOBIAS BINDetect \
     --signals control_footprints.bw treated_footprints.bw \
     --motifs motifs.jaspar \
     --genome genome.fa \
     --peaks peaks.bed \
     --cond-names control treated \
     --outdir 03_bindetect \
     --cores 8
   ```

Use biological replicates and normalization choices appropriate for the study.
Consult each subcommand's upstream help for the complete parameter contract.

### Command Mode

This is a normal TAFFISH tool app with automatic command mode. The app source is
intentionally thin and uses `TOBIAS` as its default executable.

Because `ATACorrect`, `BINDetect`, and the other TOBIAS subcommands are not
standalone executables, always retain the explicit `TOBIAS` component:

```sh
taf-tobias TOBIAS ATACorrect ...
```

Do not use `taf-tobias ATACorrect ...`; command mode would try to execute a
program literally named `ATACorrect`. A first option intended for the default
TOBIAS command can instead follow the wrapper separator, as in
`taf-tobias -- --version`.

### TAFFISH help

```sh
taf-tobias-v0.17.5-r1 --help
```

See [this release on TAFFISH Hub](https://taffish.github.io/en/apps/tobias/0.17.5-r1/) for the original help and, where available, structured guides, parameters and command previews.

## Inputs and Outputs

| Input | Meaning | Important requirements |
| --- | --- | --- |
| BAM | aligned ATAC-seq fragments | coordinate-sorted; an adjacent `.bai` is required by the main workflows |
| FASTA | reference genome | an adjacent `.fai` is expected by indexed operations |
| BED | peaks, regions, sites, or annotations | coordinates and chromosome names must match the reference and signals |
| BigWig | signal or footprint tracks | chromosome names and lengths must match the reference |
| motif file | JASPAR, MEME, TRANSFAC, or supported motif input | use `FormatMotifs --help` for conversion and joining options |
| GTF | optional gene annotation for plotting | required only by workflows that request gene tracks |

Outputs depend on the subcommand. The three main stages produce corrected and
uncorrected BigWigs plus diagnostics, footprint-score BigWigs, and BINDetect
tables/figures/per-motif site files. Plot commands produce PDF and, where
applicable, PNG output. Existing output paths may be reused or overwritten
according to the upstream subcommand's own behavior; choose separate output
directories for auditable runs.

## Technical Details

Release: [v0.17.5-r1](https://github.com/taffish/tobias/tree/v0.17.5-r1) · [Package manifest](https://github.com/taffish/tobias/blob/4de3f8e0d088672cf7b570389c32296c60e24a8d/taffish.toml) · Image: `ghcr.io/taffish/tobias:0.17.5-r1`

<details>
<summary>Package overview</summary>

`taf-tobias` packages [TOBIAS](https://github.com/loosolab/TOBIAS), a toolkit
for ATAC-seq Tn5-bias correction, footprint scoring, transcription-factor
binding inference, motif analysis, and visualization.

</details>

<details>
<summary>Package Identity</summary>

| Field | Value |
| --- | --- |
| name | `tobias` |
| command | `taf-tobias` |
| kind | `tool` |
| version | `0.17.5-r1` |
| container | `ghcr.io/taffish/tobias:0.17.5-r1` |
| native platforms | `linux/amd64`, `linux/arm64` |
| app license | Apache-2.0 |
| upstream | TOBIAS tag `v0.17.5`, MIT license |

The image is built reproducibly from the official `v0.17.5` source tag. The
source archive is checksum-verified, its declared version is checked during the
image build, and the packaged Python dependency set is frozen exactly.

</details>

<details>
<summary>Packaged Command Surface</summary>

The default command is `TOBIAS`. Its public subcommands are packaged as follows:

- footprinting: `ATACorrect`, `ScoreBigwig` (`FootprintScores` is its legacy
  alias), and `BINDetect`;
- motifs and intervals: `TFBScan`, `FormatMotifs`, `ClusterMotifs`, `ScoreBed`,
  and `SubMerge`;
- plots: `PlotAggregate`, `PlotHeatmap`, `PlotChanges`, and `PlotTracks`;
- utilities: `DownloadData`, `MergePDF`, `MaxPos`, `SubsampleBam`,
  `CreateNetwork`, `Log2Table`, and `FilterFragments`.

Two upstream helper executables are also available:

```sh
taf-tobias filter_important_factors.py --help
taf-tobias cluster_sites_by_overlap.py --help
```

</details>

<details>
<summary>Container Contents and Hidden Dependencies</summary>

In addition to TOBIAS and its pinned Python environment, the image includes:

- `samtools`, required by `SubsampleBam`;
- `bedtools`, `sed`, `sort`, and `uniq`, called by interval and motif helpers;
- Ghostscript, ImageMagick, and fonts, required by `PlotTracks` PDF/PNG output;
- compiled TOBIAS, pysam, pyBigWig, MOODS, NumPy, and SciPy components for both
  declared native platforms;
- upstream source, license, and documentation under `/opt/tobias/share/`;
- exact Python and Debian package inventories under
  `/opt/tobias/share/provenance/`.

The application virtual environment is fixed and its copy of `pip` is removed.
Do not mutate the packaged environment; create a successor app release when a
dependency change is required.

</details>

<details>
<summary>Boundaries and Known Upstream Behavior</summary>

- `DownloadData` contacts upstream S3 resources and therefore needs network
  access. The other smoke-covered paths run offline and do not silently fetch
  databases or models.
- `ClusterMotifs` needs the optional `gimmemotifs` package. Upstream TOBIAS
  0.17.5 deliberately does not include that dependency in its default package
  or environment because of its dependency conflicts, so it is not bundled in
  this image. `FormatMotifs`, `TFBScan`, and other motif functions remain
  available. Calling `ClusterMotifs` without it returns the upstream diagnostic.
- Upstream `FilterFragments` 0.17.5 declares numeric choices for `--mode` but
  parses an explicitly supplied value as text. Omit `--mode` to use its working
  default mode 1. An explicit `--mode 1` or `--mode 2` is rejected by upstream
  argument parsing.
- `SubMerge` constructs its own shell command internally. Avoid whitespace and
  shell metacharacters in its input tree, regions file, and output path.
- This app provides the upstream CLI, not a GUI or web service. It does not
  bundle reference genomes, production ATAC-seq data, a workflow scheduler,
  GPU support, or MPI support.
- Whole-genome BAM/BigWig analysis can be CPU-, memory-, and storage-intensive.
  Size `--cores` and container resources for the dataset; the tiny smoke data is
  only a packaging test.

</details>

<details>
<summary>Reproducibility and Smoke Coverage</summary>

The image records upstream tag `v0.17.5`, commit
`077a2ce265bb180df4ca289ac4fff3e6612c8b70`, and source SHA-256
`5981905fa752e2a0b3756a37075c4ba5abed66c4eeb9b2a52272dc2271cad436`.

Eleven independent smoke commands each start in a fresh container and cover
runtime identity/imports; all public help paths; motif conversion/scanning;
BigWig scoring and plotting; BAM subsampling/filtering; real `ATACorrect` and
`BINDetect` runs; `PlotTracks` PDF/PNG generation; helper scripts; secondary
utilities; and the documented network/optional-dependency boundaries. These
checks validate packaging and minimal execution, not the scientific correctness
of a production analysis.

</details>

## Troubleshooting

- If a BAM-related command cannot open its input, coordinate-sort it and create
  the index with `samtools index`; keep the BAM and `.bai` visible together.
- If chromosome lookup fails, make chromosome naming consistent across FASTA,
  BED, BAM, BigWig, and GTF files.
- If an output is not visible on the host, use input and output paths beneath a
  directory mounted or exposed by the selected TAFFISH backend.
- If `ClusterMotifs` reports that `gimmemotifs` is required, that is the
  documented optional-dependency boundary, not an incomplete TOBIAS install.

## License and Citation

TAFFISH packaging: `Apache-2.0`.

Upstream license information: MIT.

TAFFISH app packaging is Apache-2.0. TOBIAS remains MIT-licensed under its
upstream terms.

For scientific use, cite Bentsen et al. (2020), *ATAC-seq footprinting unravels
kinetics of transcription factor binding during zygotic genome activation*,
Nature Communications, DOI: [10.1038/s41467-020-18035-1](https://doi.org/10.1038/s41467-020-18035-1).

- Source: <https://github.com/loosolab/TOBIAS>
- Upstream documentation: <https://github.com/loosolab/TOBIAS/wiki>

### Citing TAFFISH

Han K et al. [TAFFISH: shell-native command-level reproducibility for bioinformatics](https://doi.org/10.1093/bioinformatics/btag825). *Bioinformatics*. 2026;42(12):btag825.
