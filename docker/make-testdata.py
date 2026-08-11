#!/usr/bin/env python3

import math
import os
import sys

import pyBigWig
import pysam


def write_text(path, text):
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)


def make_bam(outdir, genome_length):
    unsorted_bam = os.path.join(outdir, "reads.unsorted.bam")
    final_bam = os.path.join(outdir, "reads.bam")
    header = {"HD": {"VN": "1.6"}, "SQ": [{"SN": "chr1", "LN": genome_length}]}
    sequence = "ACGT" * 12 + "AC"
    qualities = pysam.qualitystring_to_array("I" * 50)

    with pysam.AlignmentFile(unsorted_bam, "wb", header=header) as bam:
        for idx in range(2000):
            start = 100 + idx * 5
            mate_start = start + 60
            for first in (True, False):
                read = pysam.AlignedSegment()
                read.query_name = f"pair{idx:04d}"
                read.query_sequence = sequence
                read.flag = 99 if first else 147
                read.reference_id = 0
                read.reference_start = start if first else mate_start
                read.mapping_quality = 60
                read.cigar = ((0, 50),)
                read.next_reference_id = 0
                read.next_reference_start = mate_start if first else start
                read.template_length = 110 if first else -110
                read.query_qualities = qualities
                bam.write(read)

    pysam.sort("-o", final_bam, unsorted_bam)
    pysam.index(final_bam)
    os.remove(unsorted_bam)


def make_bigwig(outdir, genome_length):
    path = os.path.join(outdir, "signal.bw")
    starts = list(range(0, genome_length, 10))
    ends = [start + 10 for start in starts]
    values = [4.0 + math.sin(start / 150.0) + ((start // 10) % 7) / 10.0 for start in starts]
    with pyBigWig.open(path, "w") as bigwig:
        bigwig.addHeader([("chr1", genome_length)], maxZooms=0)
        bigwig.addEntries(["chr1"] * len(starts), starts, ends=ends, values=values)


def main():
    outdir = os.path.abspath(sys.argv[1])
    os.makedirs(outdir, exist_ok=True)
    genome_length = 12000
    genome = ("ACGT" * (genome_length // 4)) + ("A" * (genome_length % 4))
    fasta = os.path.join(outdir, "genome.fa")
    write_text(fasta, ">chr1\n" + "\n".join(genome[i : i + 80] for i in range(0, len(genome), 80)) + "\n")
    pysam.faidx(fasta)

    write_text(os.path.join(outdir, "peaks.bed"), "chr1\t2000\t10000\tpeak1\n")
    write_text(
        os.path.join(outdir, "regions.bed"),
        "chr1\t2500\t2750\tregion1\nchr1\t5000\t5250\tregion2\nchr1\t7500\t7750\tregion3\n",
    )
    write_text(
        os.path.join(outdir, "tfbs.bed"),
        "chr1\t2550\t2560\tTEST1\t10\t+\n"
        "chr1\t5100\t5110\tTEST1\t9\t-\n"
        "chr1\t7600\t7610\tTEST1\t8\t+\n",
    )
    write_text(
        os.path.join(outdir, "tfbs2.bed"),
        "chr1\t2555\t2565\tTEST2\t10\t+\n"
        "chr1\t6000\t6010\tTEST2\t9\t-\n",
    )
    write_text(
        os.path.join(outdir, "motifs.jaspar"),
        ">TEST1 TEST1\n"
        "A [ 12 0 0 0 12 0 ]\n"
        "C [ 0 12 0 0 0 12 ]\n"
        "G [ 0 0 12 0 0 0 ]\n"
        "T [ 0 0 0 12 0 0 ]\n",
    )
    write_text(
        os.path.join(outdir, "genes.gtf"),
        'chr1\tfixture\ttranscript\t2201\t8000\t.\t+\t.\tgene_id "GENE1"; transcript_id "TX1"; gene_name "GENE1";\n'
        'chr1\tfixture\texon\t2201\t3000\t.\t+\t.\tgene_id "GENE1"; transcript_id "TX1"; gene_name "GENE1";\n'
        'chr1\tfixture\texon\t7001\t8000\t.\t+\t.\tgene_id "GENE1"; transcript_id "TX1"; gene_name "GENE1";\n',
    )
    write_text(os.path.join(outdir, "plot-regions.bed"), "chr1\t2400\t2800\n")
    make_bam(outdir, genome_length)
    make_bigwig(outdir, genome_length)


if __name__ == "__main__":
    main()
