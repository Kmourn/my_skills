# Local EDA tools

Use only the relevant section. Examples assume the skill directory and an authorized data root. Replace placeholder paths, names and dates. The input and output boundaries in [the skill](../SKILL.md) apply throughout. Use the existing environment and verify optional dependencies for the requested file type only.

Use Python 3.11+ for the bundled exploratory tools. Keep the approved input root narrow. Do not relax parser limits to process an unrecognized file. Preserve the original and write derived outputs separately.

Format guides cover [general scientific formats](general_scientific_formats.md), [imaging](microscopy_imaging_formats.md), [sequence files](bioinformatics_genomics_formats.md), [molecular data and trajectories](chemistry_molecular_formats.md), [spectroscopy](spectroscopy_analytical_formats.md) and [quantitative tables](proteomics_metabolomics_formats.md).

## Exact capability matrix

No automated row below implies exhaustive semantic validation.

| Formats | Tier | Bundled executable depth |
|---|---|---|
| `.csv`, `.tsv` | Automated core | Bounded UTF-8 rectangular schema/profile, missingness/group/split audit, distribution/outlier/transformation sensitivity |
| `.json` | Automated core | Bounded strict whole-document structure; duplicate keys and NaN/Infinity rejected |
| `.npy` | Automated optional | Shape/dtype plus bounded numeric sample; read-only mmap; no object dtype/pickle |
| `.npz` | Automated optional | ZIP traversal/encryption/member/size/ratio preflight, then one array at a time; no object dtype/pickle |
| `.h5`, `.hdf5` | Automated optional | Bounded hierarchy/dataset metadata only; no values/attributes, soft/external links, external storage, or filter decoding |
| `.fasta`, `.fa`, `.fna` | Automated optional | Bounded Biopython streaming record/base prefix; aggregate lengths/alphabet/GC; no IDs/sequences |
| `.fastq`, `.fq` | Automated optional | Same plus Phred+33 aggregate screen; encoding still requires confirmation |
| `.png`, `.jpg`, `.jpeg` | Automated optional | Pillow container metadata only; no pixel decoding |
| `.tif`, `.tiff`, `.ome.tif`, `.ome.tiff` | Automated optional | tifffile page/series/shape/axes/dtype metadata only; no pixels, tags, or OME-XML values |
| PDB/mmCIF/SDF/trajectories, SAM/BAM/VCF/BED/GFF, vendor microscopy, DICOM/NIfTI, mzML/JCAMP/vendor RAW, mzIdentML/mzTab/pepXML, Parquet/Excel/Zarr/NetCDF/MAT/FITS | Reference-only | Read the matching reference and use separately pinned/validated domain tooling or convert a **derived copy** to an automated format |
| Anything else | Unsupported | Stop this parser and establish the format and a safe reader before opening the content |

For the machine-readable registry, use the following examples.

```bash
python scripts/capability_manifest.py list
python scripts/capability_manifest.py inspect data.csv --root /approved/project
```

## Safe local I/O contract

Every CLI:

1. accepts a regular file inside `--root`;
2. rejects URLs, `..`, `~`, symlinks, multiply linked inputs, and special files;
3. enforces a default 64 MiB input cap and a hard 512 MiB ceiling;
4. verifies registered signatures where unambiguous and never uses generic
   content sniffing;
5. bounds rows, fields, columns, JSON nodes, archive expansion, sequence
   records/bases, HDF5 objects/depth, image elements/pages, and report size;
6. emits strict JSON or Markdown with tokenized identifiers by default;
7. writes private atomic outputs and refuses overwrite without `--force`; and
8. never makes network calls.

`--reveal-identifiers` reveals only bounded sanitized basenames/field names.
It never reveals full paths, row values, group/entity values, sequence titles,
EXIF/tag values, OME-XML, or HDF5 attribute values. Deterministic tokens are
pseudonyms, not anonymization.

## Optional command examples

General bounded report:

```bash
python scripts/eda_analyzer.py data.csv \
  --root /approved/project \
  --max-rows 100000 \
  --output data.eda.json
```

Tabular schema/profile:

```bash
python scripts/tabular_profile.py data.tsv \
  --root /approved/project \
  --missing-token NA
```

Missingness and common leakage screen:

```bash
python scripts/missingness_leakage_audit.py data.csv \
  --root /approved/project \
  --group-column condition \
  --entity-column subject_id \
  --split-column split \
  --time-column observation_time
```

Distribution/outlier/transformation sensitivity:

```bash
python scripts/distribution_sensitivity.py data.csv \
  --root /approved/project \
  --column measurement
```

Optional sequence/image metadata:

```bash
python scripts/sequence_inspector.py reads.fastq --root /approved/project
python scripts/image_inspector.py image.ome.tiff --root /approved/project
```

These examples use placeholder identifiers. Do not place direct identifiers in
commands or shared logs.

## Optional report scaffold

```bash
python scripts/report_scaffold.py \
  --input data.csv \
  --root /approved/project \
  --analysis-date YYYY-MM-DD \
  --output data.eda.md
```

When a full report is requested, adapt [the report template](../assets/report_template.md) with observed aggregate evidence,
assumptions, sensitivity analyses, and limitations. Keep direct identifiers,
raw values, paths, and sensitive metadata out of the report.

## Output interpretation

- “Not detected” means not detected within the bounded scanned scope.
- A missingness gap or split overlap is a diagnostic flag, not proof of bias or
  leakage.
- IQR fences, MAD, trimmed means, winsorized means, and log diagnostics are
  sensitivity summaries; the scripts do not modify data.
- Generic HDF5/TIFF metadata is not H5AD/Loom/OME/vendor conformance.
- Metadata-only image inspection is not pixel integrity or quantitative image
  QC.
- Sequence prefix aggregates are not complete read QC.

## Source basis

The upstream 2026-07-23 snapshot lists these sources. See the format references for context.

- Python [`csv`](https://docs.python.org/3/library/csv.html) and
  [`json`](https://docs.python.org/3/library/json.html);
- NumPy [`load`](https://numpy.org/doc/stable/reference/generated/numpy.load.html)
  and [security](https://numpy.org/doc/stable/reference/security.html);
- [pandas I/O](https://pandas.pydata.org/docs/user_guide/io.html),
  [Polars `read_csv`](https://docs.pola.rs/api/python/stable/reference/api/polars.read_csv.html),
  and [h5py links](https://docs.h5py.org/en/stable/high/group.html);
- [Biopython SeqIO](https://biopython.org/docs/latest/Tutorial/chapter_seqio.html),
  [Pillow decompression-bomb guidance](https://pillow.readthedocs.io/en/stable/reference/Image.html),
  and the [OME-TIFF specification](https://ome-model.readthedocs.io/en/stable/ome-tiff/specification.html);
- NIST [EDA handbook](https://www.itl.nist.gov/div898/handbook/eda/eda.htm),
  FDA/ICH [E9(R1)](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/e9r1-statistical-principles-clinical-trials-addendum-estimands-and-sensitivity-analysis-clinical),
  EPA [detection-limit guidance](https://www.epa.gov/system/files/documents/2025-09/wqxdetectionlimitsbestpracticesguide_final.pdf),
  and scikit-learn [data-leakage guidance](https://scikit-learn.org/stable/common_pitfalls.html);
- Benjamini–Hochberg [FDR](https://academic.oup.com/jrsssb/article/57/1/289/7035855),
  National Academies [reproducibility](https://doi.org/10.17226/25303), and
  Wilkinson et al. [FAIR principles](https://doi.org/10.1038/sdata.2016.18).
