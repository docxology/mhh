# Provenance and citation

## The two texts

William Blake wrote *The Marriage of Heaven and Hell*. The checked-in [Blake texts](../mhh/) are Markdown transcriptions, and the corresponding [SAN modules](../san/) are attributed to Daniel Ari Friedman. The right-hand column presents the transcribed poem, including the Song of Liberty and Chorus. The left-hand column presents the speculative commentary.

The exact Blake copy, source edition, or modern transcription used to prepare the repository text remains unrecorded. The William Blake Archive’s electronic edition of Copy A and the Library of Congress’s digitized copy are references for comparison. Source attribution to either witness would require collation against the repository text. [William Blake Archive, Copy A](https://blog.blakearchive.org/2016/08/30/the-marriage-of-heaven-and-hell-copy-a/) · [Library of Congress copy](https://www.loc.gov/item/50041675/)

## Published versions

Zenodo lists the work as *Synthesis of Agent and Niche* and credits Daniel Friedman of the Active Inference Institute. The concept DOI groups the versions. Use the version DOI when citing an exact PDF. [ORCID](https://orcid.org/0000-0001-6232-9096) · [Concept DOI](https://doi.org/10.5281/zenodo.17235137)

| Version | Published | Deposited PDF | Reference |
| --- | --- | --- | --- |
| v1 | 2025-09-30 | `SAN_DAF_9-30-2025.pdf`, 189,862 bytes | [Version DOI](https://doi.org/10.5281/zenodo.17235138) · [Matching Git copy](https://github.com/docxology/mhh/blob/20761bee6149fe489111f4d26b3ec2f942ffd023/san_complete.pdf) |
| v2 | 2025-10-01 | `SAN_DAF_10-01-2025.pdf`, 196,024 bytes | [Version DOI](https://doi.org/10.5281/zenodo.17243488) · [Retained Git copy](../SAN_DAF_10-01-2025.pdf) |

To cite the retained edition, use Friedman, Daniel (2025). *Synthesis of Agent and Niche* (v2). Zenodo. [DOI 10.5281/zenodo.17243488](https://doi.org/10.5281/zenodo.17243488) · [Citation metadata](../CITATION.cff)

The v2 PDF’s first page still prints the v1 DOI and September 30 date. The Zenodo v2 record and deposited file identify the October 1 version. Keep the PDF’s historical front matter intact. [Zenodo v2 record](https://zenodo.org/records/17243488)

## Verify the retained v2

The two checked-in filenames identify the same v2 bits. Use the following check from the source root.

```sh
sha256sum --check <<'SHA256'
89d8d1251696fedeb6db0f31bdeb30cdfcc0f8406d798f89475005794a8566e3  SAN_DAF_10-01-2025.pdf
89d8d1251696fedeb6db0f31bdeb30cdfcc0f8406d798f89475005794a8566e3  san_complete.pdf
SHA256
```

The v1 deposit has SHA-256 `0c67f9bf3cb741cd2ac27a3cb776ae25770337dd49f0f3bb9fbcf6193fb5a1fc` and 44 pages. The 46-page v2 deposit is the comparison baseline for fresh review output. [Zenodo v1 record](https://zenodo.org/records/17235138) · [Rendering guide](manuscript/README.md)

## Rights and font attribution

Both Zenodo records list Apache License 2.0 for the deposited edition, and the repository’s software, documentation, and commentary are licensed under [Apache License 2.0](../LICENSE). The [Blake transcriptions](../mhh/) reproduce a public-domain work; the retained PDFs are the v2 deposit. Identify the terms of any modern transcription or third-party assets independently before redistributing source material. The local renderer uses the [font families described in the manuscript guide](manuscript/README.md#install-the-rendering-environment). [Zenodo v1 license](https://zenodo.org/records/17235138) · [Zenodo v2 license](https://zenodo.org/records/17243488)
