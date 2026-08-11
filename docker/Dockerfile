ARG PYTHON_IMAGE=python:3.12-slim-bookworm

FROM ${PYTHON_IMAGE} AS builder

ARG TOBIAS_VERSION=0.17.5
ARG TOBIAS_TAG=v0.17.5
ARG TOBIAS_COMMIT=077a2ce265bb180df4ca289ac4fff3e6612c8b70
ARG TOBIAS_SOURCE_SHA256=5981905fa752e2a0b3756a37075c4ba5abed66c4eeb9b2a52272dc2271cad436

ENV DEBIAN_FRONTEND=noninteractive
ENV PIP_DISABLE_PIP_VERSION_CHECK=1
ENV PIP_NO_CACHE_DIR=1
ENV PIP_DEFAULT_TIMEOUT=120
ENV PIP_RETRIES=5
ENV PYTHONNOUSERSITE=1
ENV MPLBACKEND=Agg

RUN set -eux; \
    for attempt in 1 2 3 4 5; do \
      if apt-get -o Acquire::Retries=3 update \
       && apt-get -o Acquire::Retries=3 install -y --no-install-recommends \
            build-essential \
            ca-certificates \
            curl \
            libcurl4-openssl-dev \
            zlib1g-dev; then \
        break; \
      fi; \
      if [ "${attempt}" = "5" ]; then exit 1; fi; \
      apt-get clean; \
      rm -rf /var/lib/apt/lists/*; \
      sleep 5; \
    done; \
    rm -rf /var/lib/apt/lists/*

COPY docker/constraints.txt /tmp/constraints.txt

RUN set -eux; \
    curl --http1.1 -fSL --retry 5 --retry-delay 2 --retry-all-errors \
      "https://codeload.github.com/loosolab/TOBIAS/tar.gz/refs/tags/${TOBIAS_TAG}" \
      -o "/tmp/tobias-${TOBIAS_TAG}.tar.gz"; \
    echo "${TOBIAS_SOURCE_SHA256}  /tmp/tobias-${TOBIAS_TAG}.tar.gz" \
      | sha256sum -c -; \
    mkdir -p /tmp/tobias-source /tmp/tobias-wheels; \
    tar -xzf "/tmp/tobias-${TOBIAS_TAG}.tar.gz" \
      -C /tmp/tobias-source --strip-components=1; \
    test "$(sed -n 's/^__version__ = "\([^"]*\)"/\1/p' /tmp/tobias-source/tobias/__init__.py)" = "${TOBIAS_VERSION}"; \
    python -m venv /opt/tobias-build; \
    /opt/tobias-build/bin/python -m pip install --upgrade pip setuptools wheel; \
    /opt/tobias-build/bin/python -m pip wheel \
      --constraint /tmp/constraints.txt \
      --wheel-dir /tmp/tobias-wheels \
      /tmp/tobias-source; \
    python -m venv /opt/tobias; \
    /opt/tobias/bin/python -m pip install \
      --no-index \
      --find-links /tmp/tobias-wheels \
      "tobias==${TOBIAS_VERSION}"; \
    /opt/tobias/bin/python -m pip check; \
    mkdir -p \
      /opt/tobias/share/doc/tobias \
      /opt/tobias/share/licenses/tobias \
      /opt/tobias/share/provenance \
      /opt/tobias/share/source/tobias \
      /opt/tobias/share/testdata; \
    install -m 0644 \
      /tmp/tobias-source/README.md \
      /tmp/tobias-source/CHANGES \
      /tmp/tobias-source/pyproject.toml \
      /opt/tobias/share/doc/tobias/; \
    install -m 0644 /tmp/tobias-source/LICENSE \
      /opt/tobias/share/licenses/tobias/LICENSE; \
    install -m 0644 "/tmp/tobias-${TOBIAS_TAG}.tar.gz" \
      "/opt/tobias/share/source/tobias/tobias-${TOBIAS_TAG}.tar.gz"; \
    /opt/tobias/bin/python -m pip freeze --all | sort \
      > /opt/tobias/share/provenance/python-packages.freeze.txt; \
    { \
      printf 'upstream_repo=https://github.com/loosolab/TOBIAS\n'; \
      printf 'upstream_tag=%s\n' "${TOBIAS_TAG}"; \
      printf 'upstream_commit=%s\n' "${TOBIAS_COMMIT}"; \
      printf 'source_url=https://codeload.github.com/loosolab/TOBIAS/tar.gz/refs/tags/%s\n' "${TOBIAS_TAG}"; \
      printf 'source_sha256=%s\n' "${TOBIAS_SOURCE_SHA256}"; \
      printf 'python=3.12\n'; \
      printf 'cluster_motifs_optional_dependency=gimmemotifs-not-bundled-by-upstream-default\n'; \
    } > /opt/tobias/share/provenance/source.txt

COPY docker/make-testdata.py /tmp/make-testdata.py

RUN set -eux; \
    /opt/tobias/bin/python /tmp/make-testdata.py /opt/tobias/share/testdata; \
    rm -f /tmp/make-testdata.py; \
    rm -rf \
      /opt/tobias/lib/python3.12/site-packages/pip \
      /opt/tobias/lib/python3.12/site-packages/pip-*.dist-info; \
    rm -f /opt/tobias/bin/pip /opt/tobias/bin/pip3 /opt/tobias/bin/pip3.12; \
    rm -rf \
      /opt/tobias/lib/python3.12/site-packages/logomaker/examples \
      /opt/tobias/lib/python3.12/site-packages/logomaker/tutorials \
      /opt/tobias/lib/python3.12/site-packages/numpy/_core/include \
      /opt/tobias/lib/python3.12/site-packages/pybedtools/include \
      /opt/tobias/lib/python3.12/site-packages/pysam/include; \
    rm -f \
      /opt/tobias/lib/python3.12/site-packages/svist4get/svist4get_data/S.cerevisiae.dna.fa \
      /opt/tobias/lib/python3.12/site-packages/svist4get/svist4get_data/S.cerevisiae.dna.fa.fai \
      /opt/tobias/lib/python3.12/site-packages/svist4get/svist4get_data/S.cerevisiae.gtf; \
    find /opt/tobias/lib/python3.12/site-packages/pybedtools -maxdepth 1 -type f \
      \( -name '*.cpp' -o -name '*.pyx' -o -name '*.pxd' \) -delete; \
    find /opt/tobias/lib/python3.12/site-packages -type d \
      \( -name tests -o -name test \) \
      ! -path '*/logomaker/tests' \
      -prune -exec rm -rf '{}' +; \
    find /opt/tobias -type d -name __pycache__ \
      -prune -exec rm -rf '{}' +; \
    find /opt/tobias -type f \
      \( -name '*.pyc' -o -name '*.pyo' -o -name '*.a' \) -delete; \
    find /opt/tobias -type f -name '*cpython-312*.so' \
      -exec strip --strip-unneeded '{}' +

FROM ${PYTHON_IMAGE}

ARG TOBIAS_VERSION=0.17.5
ARG TOBIAS_TAG=v0.17.5
ARG TOBIAS_SOURCE_SHA256=5981905fa752e2a0b3756a37075c4ba5abed66c4eeb9b2a52272dc2271cad436

ENV DEBIAN_FRONTEND=noninteractive
ENV PATH=/opt/tobias/bin:${PATH}
ENV PYTHONNOUSERSITE=1
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONWARNINGS=ignore::SyntaxWarning
ENV MPLBACKEND=Agg
ENV MPLCONFIGDIR=/tmp/matplotlib
ENV XDG_CACHE_HOME=/tmp
ENV OPENBLAS_NUM_THREADS=1
ENV OMP_NUM_THREADS=1

RUN set -eux; \
    for attempt in 1 2 3 4 5; do \
      if apt-get -o Acquire::Retries=3 update \
       && apt-get -o Acquire::Retries=3 install -y --no-install-recommends \
            bash \
            bedtools \
            ca-certificates \
            coreutils \
            findutils \
            fontconfig \
            fonts-dejavu-core \
            ghostscript \
            grep \
            imagemagick \
            libcurl4 \
            libgomp1 \
            libstdc++6 \
            samtools \
            sed; then \
        break; \
      fi; \
      if [ "${attempt}" = "5" ]; then exit 1; fi; \
      apt-get clean; \
      rm -rf /var/lib/apt/lists/*; \
      sleep 5; \
    done; \
    rm -rf /var/lib/apt/lists/*; \
    if test -f /etc/ImageMagick-6/policy.xml; then \
      sed -i 's#<policy domain="coder" rights="none" pattern="PDF" />#<policy domain="coder" rights="read" pattern="PDF" />#' \
        /etc/ImageMagick-6/policy.xml; \
    fi

COPY --from=builder /opt/tobias /opt/tobias
COPY docker/tobias-smoke /usr/local/bin/tobias-smoke

RUN set -eux; \
    chmod 0755 /usr/local/bin/tobias-smoke; \
    dpkg-query -W > /opt/tobias/share/provenance/debian-packages.tsv; \
    command -v TOBIAS; \
    command -v filter_important_factors.py; \
    command -v cluster_sites_by_overlap.py; \
    command -v samtools; \
    command -v bedtools; \
    command -v gs; \
    command -v convert; \
    test "$(TOBIAS --version)" = "${TOBIAS_VERSION}"; \
    TOBIAS --help 2>&1 | grep -F 'ATACorrect' >/dev/null; \
    TOBIAS ScoreBigwig --help 2>&1 | grep -F 'ScoreBigwig calculates scores' >/dev/null; \
    python -c 'import importlib.metadata as md; assert md.version("tobias") == "0.17.5"; import MOODS, adjustText, boto3, logomaker, matplotlib, numpy, pandas, pyBigWig, pybedtools, pysam, scipy, seaborn, sklearn, svist4get, xlsxwriter, yaml; import tobias.utils.ngs, tobias.utils.sequences, tobias.utils.signals'; \
    test ! -e /opt/tobias/bin/pip; \
    test -z "$(find /opt/tobias -type f \( -name '*.a' -o -name '*.pyc' -o -name '*.pyo' \) -print -quit)"; \
    test -z "$(find /opt/tobias -type d -name __pycache__ -print -quit)"; \
    echo "${TOBIAS_SOURCE_SHA256}  /opt/tobias/share/source/tobias/tobias-${TOBIAS_TAG}.tar.gz" \
      | sha256sum -c -; \
    sh -n /usr/local/bin/tobias-smoke; \
    tobias-smoke identity

WORKDIR /root

ENV TAFFISH_ENV=TAFFISH
ENV TAFFISH_NAME=tobias
