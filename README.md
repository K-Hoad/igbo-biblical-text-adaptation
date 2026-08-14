# Igbo Biblical Text Adaptation and Benchmarking

## Project Overview

This project focuses on the adaptation and linguistic evaluation of an Igbo biblical text dataset. The raw data consisted of Igbo Bible texts obtained from an online source. The dataset was adapted using Adaption Labs and then published on Hugging Face.

The adapted dataset contains 5,000 samples with four fields: `text`, `enhanced_prompt`, `enhanced_completion`, and `response_constraints`.

## Dataset

The adapted dataset is available on Hugging Face:

https://huggingface.co/datasets/Khaycee/adaption-igbo-biblical-texts

The project used the **Adapt an Existing Dataset** option in Adaption Labs. The Invent a Dataset option was not used because of limited available credits.

## Linguistic Focus

The benchmark focuses on the phonotactic and orthographic adaptation of biblical lexical items in Igbo, with particular attention to foreign-origin names and words containing consonant sequences.

Because adjacent consonant letters in written Igbo do not always represent phonological consonant clusters, the benchmark does not automatically classify every consonant sequence as a cluster or an error. Instead, the analysis examines how biblical lexical forms are represented before and after dataset adaptation.

## Benchmark

The benchmark was carried out in Python using the raw `text` field and the adapted `enhanced_completion` field.

Six groups of biblical lexical items were examined:

- Jesus
- Christ
- Moses
- Abraham
- Israel
- Jerusalem

Two main measures were calculated:

1. **Dominant-form consistency:** how often the most common form was maintained in the adapted dataset.
2. **Adaptation-induced variant rate:** the proportion of forms found in the adapted data that were not present in the raw data.

Candidate consonant sequences in biblical and foreign-origin lexical items were also examined.

## Results

| Lexical Item | Dominant Form | Consistency | New-Variant Rate |
|---|---|---:|---:|
| Jesus | Jisọs | 79.15% | 20.85% |
| Christ | Kraịst | 94.70% | 5.30% |
| Moses | Mosis | 82.76% | 17.24% |
| Abraham | Ebraham | 81.63% | 18.37% |
| Israel | Izrel | 94.34% | 5.66% |
| Jerusalem | Jerusalem | 92.86% | 7.14% |

The results show that the adapted dataset generally maintained the dominant biblical forms, but adaptation also introduced new spelling variants. The highest new-variant rate was found for the Jesus group (20.85%), followed by Abraham (18.37%) and Moses (17.24%).

These variants are not automatically treated as linguistic errors. They may represent orthographic variation, phonotactic adaptation, or inconsistencies introduced during dataset adaptation.

## Repository Contents

- `benchmark_igbo_phonotactics.py` — Python script used for the benchmark
- `README.md` — project description and benchmark summary

## Tools

- Adaption Labs
- Hugging Face
- Python
- Hugging Face `datasets` library
