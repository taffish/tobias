taf-tobias 0.17.5-r1

TOBIAS toolkit for ATAC-seq Tn5-bias correction, footprint scoring,
transcription-factor binding inference, motif analysis, and visualization.

Usage:
  taf-tobias [TAF-APP-OPTION]
  taf-tobias -- [TOBIAS-OPTION]
  taf-tobias TOBIAS SUBCOMMAND [ARGS...]
  taf-tobias IN-CONTAINER-COMMAND [ARGS...]
TAF app options:
  -h, --help       Show this installed-app help
  -v, --version    Show package and command version
  --compile        Print generated shell code instead of running it
  --               Stop parsing TAFFISH wrapper options

Upstream help and identity:
  taf-tobias -- --help
  taf-tobias -- --version
  taf-tobias TOBIAS ATACorrect --help
  taf-tobias TOBIAS ScoreBigwig --help
  taf-tobias TOBIAS BINDetect --help
Core workflow:
  1. Correct Tn5 bias in a coordinate-sorted, indexed ATAC-seq BAM:
     taf-tobias TOBIAS ATACorrect --bam sample.bam --genome genome.fa \
       --peaks peaks.bed --outdir 01_atacorrect --cores 8
  2. Calculate footprint scores from the corrected BigWig:
     taf-tobias TOBIAS ScoreBigwig \
       --signal 01_atacorrect/sample_corrected.bw --regions peaks.bed \
       --output 02_footprints.bw --cores 8

  3. Infer motif-associated binding for one or more conditions:
     taf-tobias TOBIAS BINDetect \
       --signals control.bw treated.bw --motifs motifs.jaspar \
       --genome genome.fa --peaks peaks.bed \
       --cond-names control treated --outdir 03_bindetect --cores 8
Subcommand groups:
  footprinting   ATACorrect, ScoreBigwig, FootprintScores, BINDetect
  motif/regions  TFBScan, FormatMotifs, ClusterMotifs, ScoreBed, SubMerge
  plotting       PlotAggregate, PlotHeatmap, PlotChanges, PlotTracks
  utilities      DownloadData, MergePDF, MaxPos, SubsampleBam,
                 CreateNetwork, Log2Table, FilterFragments
Packaged helper commands:
  taf-tobias filter_important_factors.py --help
  taf-tobias cluster_sites_by_overlap.py --help

Command-mode rule:
  TOBIAS subcommands are not standalone executables. Keep the word TOBIAS:
    taf-tobias TOBIAS ATACorrect ...
  Do not use "taf-tobias ATACorrect ..."; it would look for an executable
  literally named ATACorrect inside the container.

Inputs:
  BAM       coordinate-sorted ATAC-seq alignments with adjacent .bai index
  FASTA     reference genome with adjacent .fai index
  BED       peaks, regions, sites, or annotations using matching chromosomes
  BigWig    signal or footprint tracks using matching chromosomes and lengths
  motifs    JASPAR, MEME, TRANSFAC, or another format accepted by FormatMotifs
  GTF       optional gene annotation for plotting tracks

Key outputs:
  ATACorrect    corrected/uncorrected BigWigs and diagnostic PDF
  ScoreBigwig   footprint-score BigWig
  BINDetect     result tables, figures, and per-motif binding-site files
  plot tools    PDF and, where applicable, PNG output

Important boundaries:
  - DownloadData needs network access to upstream S3 resources.
  - ClusterMotifs needs optional gimmemotifs, which upstream 0.17.5 excludes
    from its default environment; it is intentionally not bundled here.
  - FilterFragments works with its default mode 1. Upstream 0.17.5 rejects
    explicitly supplied --mode 1 or --mode 2 because of an argument-type bug.
  - SubMerge internally builds a shell command; avoid whitespace and shell
    metacharacters in its input tree, regions file, and output path.
  - Whole-genome runs may need substantial CPU, RAM, and storage. Set --cores
    and container resources for the dataset. No GPU or MPI is required.
  - Keep all inputs and outputs under paths visible to the container backend.

Runtime:
  default command: TOBIAS 0.17.5
  helpers: samtools, bedtools, sed, sort, uniq, Ghostscript, ImageMagick, fonts
  image: ghcr.io/taffish/tobias:0.17.5-r1
  platforms: linux/amd64, linux/arm64

Upstream:
  source: https://github.com/loosolab/TOBIAS
  docs: https://github.com/loosolab/TOBIAS/wiki
  upstream license: MIT
  citation DOI: 10.1038/s41467-020-18035-1
