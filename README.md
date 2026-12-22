---
pretty_name: "Zambezi NLU: Multilingual Maternal & SRH Health Dataset"
license: cc-by-4.0
language:
  - en
  - sn
  - nd
  - ny
  - toi
  - bem
  - loz
multilinguality: multilingual
size_categories:
  - 1K<n<10K
task_categories:
  - question-answering
  - text-generation
  - text-classification
tags:
  - medical
  - maternal-health
  - sexual-and-reproductive-health
  - cervical-cancer
  - code-switching
  - african-languages
  - zambia
  - zimbabwe
---

# Zambezi NLU: Multilingual Maternal & SRH Health Dataset

**Zambezi NLU** is a multilingual maternal and SRH health Natural Language Understanding (NLU) dataset developed by Dawa Health to support research, development and evaluation of NLP systems for African languages.

It covers seven languages: English, Shona, Ndebele, Nyanja, Tonga, Bemba and Lozi.

The dataset provides structured pregnancy and maternal health information to support multilingual conversational AI, question answering, semantic understanding and digital maternal health assistants. It also includes an English cervical cancer FAQ of 100 question-and-answer pairs, 1,729 multi-turn Shona–English and English health conversations with a train/val/test split, a QnA folder of 2,118 single-exchange question-and-answer rows in all seven languages (1,865 train and 253 validation) with revised multi-turn validation and test files, and an English benchmark for testing whether a system recognises the assumptions built into health questions. The benchmark covers maternal health, sexual and reproductive health, cervical cancer and neonatal health.

| | |
|---|---|
| **Version** | 1.1 (22 December 2026). See the [changelog](#changelog). |
| **Dataset format** | JSON and JSONL |
| **License** | [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/) |
| **Copyright** | © 2026 Dawa Health |
| **Funding** | Grand Challenges Canada, UNICEF Femtech Ventures, and TogetHER for Health |
| **Contact** | developers@dawa-health.com |

## Contents

| Part | Location | Description |
|---|---|---|
| Pregnancy information (JSON) | [`data/pregnancy/json/`](data/pregnancy/json/) | Week-by-week pregnancy information, one structured file per language |
| Pregnancy information (JSONL) | [`data/pregnancy/jsonl/`](data/pregnancy/jsonl/) | The same content with one record per week (40 lines), one file per language |
| Combined file | [`data/pregnancy/jsonl/combined_multilingual.jsonl`](data/pregnancy/jsonl/combined_multilingual.jsonl) | All seven languages in one JSONL file with one shared schema (280 lines) |
| Cervical cancer FAQ | [`data/cervical-cancer/`](data/cervical-cancer/) | 100 question-and-answer pairs in each of the seven languages, in JSON and JSONL |
| Multi-turn conversations | [`data/conversations/multiturn/`](data/conversations/multiturn/README.md) | 1,729 multi-turn conversations (3 to 15 exchanges each) in Shona–English and English, with a train/val/test split |
| Question-answering data | [`data/question-answering/`](data/question-answering/) | 1,865 train and 253 validation single-exchange rows in seven languages, plus revised multi-turn validation and test files (173 conversations each) |
| Benchmark | [`data/benchmarks/`](data/benchmarks/README.md) | 821 assumptions from 657 questions on maternal health, SRH, cervical cancer and neonatal health, with veracity and assumption-type labels |

## Languages and authors

Each language set covers 40 weeks of pregnancy and was written and reviewed by first-language speakers. The authors are health and development professionals: medical doctors, medical licentiates, clinical officers, a midwife, a physiotherapist and development specialists.

| Language | Files | Authors |
|---|---|---|
| English | `data/pregnancy/json/DawaMom_English_dataset.json`, `data/pregnancy/jsonl/dawamom_english.jsonl` | Tafadzwa K Munzwa (MD), Takunda G Mugwagwa (MD), Farai V Mutanga (MD) |
| Shona | `data/pregnancy/json/DawaMom_Shona_dataset.json`, `data/pregnancy/jsonl/dawamom_shona.jsonl` | Tinowimba Katsumbe (MD), Tafadzwa Muchoza (MD), Wisdom Mukoko (MD), Charles Zhou (MD) |
| Ndebele | `data/pregnancy/json/DawaMom_isiNdebele_dataset.json`, `data/pregnancy/jsonl/dawamom_isindebele.jsonl` | Zanele Dube (MD), Vezilizwi Maphosa (MD), Sibongikhosi Moyo (MD), Talent Mujombi (MD), Nobukhosi Ndlovu (MD) |
| Nyanja | `data/pregnancy/json/DawaMom_chiNyanja_dataset.json`, `data/pregnancy/jsonl/dawamom_chinyanja.jsonl` | Charity S Phiri (ML), Aaron Chiwala (DS), Precious Milanzi (ML) |
| Tonga | `data/pregnancy/json/DawaMom_chiTonga_dataset.json`, `data/pregnancy/jsonl/dawamom_chitonga.jsonl` | Angela S Chikambwe (CO), Mercy Musonda (CO), Judy Mweemba (DS) |
| Bemba | `data/pregnancy/json/DawaMom_Bemba_dataset.json`, `data/pregnancy/jsonl/dawamom_bemba.jsonl` | Mumbi Chileshe (CO), Audrine Chitalu (CO) |
| Lozi | `data/pregnancy/json/DawaMom_lozi_dataset.json`, `data/pregnancy/jsonl/dawamom_lozi.jsonl` | Hilda M Lifumbo (MW), Kamutumwa S Imanga (PT) |

Key to qualifications: **MD** medical doctor · **ML** medical licentiate · **CO** clinical officer · **MW** midwife · **PT** physiotherapist · **DS** development specialist

English terms inside the local-language text were kept on purpose, because speakers code-switch.

## Cervical cancer FAQ

[`data/cervical-cancer/faq/`](data/cervical-cancer/faq/) contains the cervical-cancer FAQ data in all seven languages: English, Bemba, Nyanja, Lozi, Tonga, Shona and Ndebele. The English set has 100 question-and-answer pairs written for the Zambian care context, covering causes and HPV, vaccination, screening (Pap smear, VIA, HPV testing), diagnosis and staging, treatment, and prevention programmes.

The other sets are translations of the English set, with the same ids. The Bemba, Nyanja, Lozi and Tonga sets were translated by first-language speakers. In the Tonga set, typing slips, misspelt technical terms and figures that disagreed with the English were corrected. The Shona and Ndebele sets were translated with Claude, using the terms of the Shona and Ndebele pregnancy sets, and then checked and confirmed by the project team. Every language has a JSON file, with the questions grouped under `layman_questions` and `medical_professional_questions`, and a JSONL file with one pair per line and `id`, `audience`, `question` and `answer` fields. Both are generated from the Python sources in [`data/cervical-cancer/source/`](data/cervical-cancer/source/). Some answers contain text that is still a draft awaiting review by first-language speakers:

- Bemba question 64, which had no answer.
- The parts of Lozi questions 77 and 84 that the Lozi translation had left out.
- The parts of Tonga question 41 (the sixfold risk with HIV) and question 100 (the supply side) that the Tonga translation had left out.

| | |
|---|---|
| Files | `cervical_cancer-faq.json` and `.jsonl` (English), `cervical_cancer-faq-bemba.json` and `.jsonl` (Bemba), `cervical_cancer-faq-chinyanja.json` and `.jsonl` (Nyanja), `cervical_cancer-faq-lozi.json` and `.jsonl` (Lozi), `cervical_cancer-faq-tonga.json` and `.jsonl` (Tonga), `cervical_cancer-faq-shona.json` and `.jsonl` (Shona), `cervical_cancer-faq-ndebele.json` and `.jsonl` (Ndebele) |
| Size | 100 question-and-answer pairs per language |
| Audiences | `layman` (ids 1 to 50), `medical_professional` (ids 51 to 100) |
| Languages | English, Bemba, Nyanja, Lozi, Tonga, Shona, Ndebele |

Unlike the benchmark, the FAQ can be used as training data.

## Multi-turn conversations

The [`data/conversations/multiturn/`](data/conversations/multiturn/README.md) folder holds 1,729 multi-turn conversations (3 to 15 exchanges each) for fine-tuning a health information assistant for women and families who speak Shona, English, or a mix of both. The conversations cover pregnancy and birth, women's health, sexual and reproductive health (SRH), and children's health. The assistant they model is not a doctor and cannot examine anyone.

| File | What it is | Use for training? |
|---|---|---|
| `dawamom_train.jsonl` | 1,383 rows (80.0%) | Yes |
| `dawamom_val.jsonl` | 173 rows (10.0%) | Validation only |
| `dawamom_test.jsonl` | 173 rows (10.0%) | Final evaluation only |
| `split_manifest.json` | `id` to `train` / `val` / `test`. This file defines the split. | n/a |
| `make_split.py` | Builds the splits from the full file of 1,729 conversations, which is not in this repository. The three split files together hold every conversation. | n/a |

| | |
|---|---|
| Language | 1,253 Shona–English mix (`sn-en`), 476 English (`en`) |
| Exchanges per conversation | 3 to 15 |
| Topics | 25, led by antenatal care, child illness, pregnancy discomforts, SRH screening and newborn |
| Triage levels | `self_care`, `info_only`, `routine_clinic`, `same_day_clinic`, `emergency` |
| Country | 1,405 `any`, 245 `ZW`, 79 `ZM` |

**Row format.** Each row has an `id`, a `messages` list (one system prompt, then alternating `user` and `assistant` turns) and a `meta` object with topic, life stage, danger signs, triage path, remedies, country, authoring and review status. Use the same system prompt at inference and compute loss on assistant turns only. Assistant turns use Markdown.

**Split.** Whole groups of conversations that share a seed id are assigned to the same split, so there is no seed overlap between train, val and test. The split is stratified on opener source, language and triage level. The manifest defines the split: when adding rows, assign only the new ones and leave existing assignments unchanged. Do not edit the split files by hand.

**Review status.** Most conversations are simulated from real questions, not recorded dialogues, so results on this data are not performance with real users. All 1,729 conversations are clinician reviewed, including all 449 emergency conversations. They include 446 rows that were checked by AI against Zambian national guidelines and then reviewed by a clinician against the same protocols. Rows on suicidal thoughts, postnatal depression, intimate partner violence and sexual assault should be read in full before use.

**Scope.** The multi-turn data covers Shona and English only, with no Ndebele, Bemba, Nyanja, Tonga or Lozi. 79 rows depend on Zambian services and 244 on Zimbabwean ones. The single-exchange rows in [question-answering data](#question-answering-data) cover all seven languages. See the [multi-turn README](data/conversations/multiturn/README.md) for the full field reference, split balance and known imbalances.

**Source data.** 964 conversations open with a lightly cleaned transcription from ECHO, a DawaMom data source. The recordings are published by Dawa Health as an audio speech-recognition (ASR) dataset on Hugging Face: [dawahealth/Zambezi_ECHO_v1](https://huggingface.co/datasets/dawahealth/Zambezi_ECHO_v1) (DOI: 10.57967/hf/12316), a gated Shona–English dataset of maternal-health questions. Dawa Health releases the transcriptions in this repository under CC BY 4.0, like the rest of the dataset. The audio stays on Hugging Face under that dataset's own license and gated-access terms.

## Question-answering data

The [`data/question-answering/`](data/question-answering/) folder holds single-exchange question-and-answer rows for fine-tuning, in all seven languages, and revised versions of the multi-turn validation and test sets.

| File | Rows | What it is |
|---|---|---|
| `train_single_turn.jsonl` | 1,865 | Single-exchange training rows |
| `val_single_turn.jsonl` | 253 | Single-exchange validation rows |
| `val_multi_turn.txt` | 173 | Multi-turn validation conversations |
| `test_multi_turn.txt` | 173 | Multi-turn test conversations |
| `train_multi_turn.txt` | 0 | Empty (one line break) |

The cervical-cancer FAQ data is grouped by topic in [`data/cervical-cancer/faq/`](data/cervical-cancer/faq/), with source files in `data/cervical-cancer/source/`.

The two multi-turn `.txt` files are JSON Lines despite the extension. There is no single-turn test file.

### Single-exchange rows

Each row is one user question and one assistant answer, with the same system prompt in every row:

> You are a maternal health assistant. Answer in the same language and mixing of languages the person uses. Give clear, supportive guidance, and tell the person to go to a clinic or hospital right away if there are danger signs.

The `lang` field uses `english`, `shona`, `ndebele`, `chinyanja`, `tonga`, `bemba` and `lozi`. `chinyanja` is the Nyanja set.

| Language | Train | Validation |
|---|---|---|
| English | 1,067 | 132 |
| Lozi | 181 | 25 |
| Bemba | 169 | 25 |
| Nyanja (`chinyanja`) | 165 | 24 |
| Ndebele | 99 | 16 |
| Tonga | 96 | 17 |
| Shona | 88 | 14 |
| Total | 1,865 | 253 |

The `source` field says where a row came from.

| source | Train | Validation | Languages | Row ids |
|---|---|---|---|---|
| `week_qa` | 586 | 102 | All seven | `<language>-w<week>-<part>`, where the part is overview, description, baby, body, tips, planning or avoid (one row has `iron`) |
| `guides` | 329 | 40 | Bemba, Nyanja, Lozi, English | `cervical-<language>-<n>` |
| `drafts` | 756 | 84 | English | Start with the name of a source document (see below) |
| `conversations` | 146 | 27 | 137 English, 4 Shona, 3 Nyanja, 2 Bemba in train; 26 English, 1 Nyanja in validation | `row<n>` |
| `added_for_review` | 48 | 0 | English | `added-<type>-<nn>` |

The `drafts` row ids start with a document name, kept as written in the ids. In the training file the counts are CaCx screening guideline (160), Obs and Gyn (153), DHS Data (123), FINAL (96), Zambia STIs Treatment Guidelin (85), OB protocols and guidelines v1 (76), OBGY Guidelines and Protocols_ (59) and Essential (4). Twenty-nine training rows have ids ending in `-dup<n>`, which are variants of another row.

The `conversations` rows are simulated user conversations, not conversations with real users. They are part of the training file (146 rows) and the validation file (27 rows).

The 48 `added_for_review` rows are English and split by type: nuance (9), danger (9), missing_info (8), myth (8), no_diagnosis (8) and third_person (6).

Answers are a median of 364 words in train (maximum 725) and 463 words in validation (maximum 637). 1,206 of the 1,865 training answers contain Markdown bold.

### Multi-turn validation and test files

`val_multi_turn.txt` and `test_multi_turn.txt` each hold 173 conversations of 3 to 15 exchanges. In validation, 126 conversations are labelled `shona` (Shona–English mix) and 47 `english`. In test, 125 are `shona` and 48 `english`. Every row has `source` set to `dawamom`.

The row ids are the same ids that are in `data/conversations/multiturn/dawamom_val.jsonl` and `data/conversations/multiturn/dawamom_test.jsonl`, and the system and user turns are identical. Every assistant turn is different: all 1,307 in validation and all 1,289 in test were rewritten. Rows use `row_id` where the multi-turn folder uses `id`, and they have no `meta` object. Say which version you evaluated on when you report results.

### Known issues in the QnA folder

- Three ids appear in both `train_single_turn.jsonl` and `val_single_turn.jsonl` with different text: `CaCx screening guideline-0014-q1`, `CaCx screening guideline-0011-q1` and `CaCx screening guideline-0015-q3`. No question or answer text is identical between the two files, but the 0015-q3 pair is a close paraphrase (HIV and treated cervical changes, follow-up).
- Eleven questions occur more than once in the training file.
- Of the 87 language-and-week combinations in the validation `week_qa` rows, 77 also have training rows from the same language and week.
- Rows carry no review status field. The multi-turn folder has one.
- `drafts` rows were written from the documents named in their ids. Confirm that those documents' terms allow redistribution before reusing the rows.
- `train_multi_turn.txt` is empty, so there is no revised multi-turn training file.

## Benchmark

The [Zambezi NLU Benchmark](data/benchmarks/README.md) pairs each question with an assumption it carries, a label for whether that assumption is true, and a label for the kind of assumption it is. It is written in plain patient-style English for the Zambian care context.

It is intended for evaluation only. Do not use it as training data, or results on it will no longer be meaningful.

| | |
|---|---|
| File | `data/benchmarks/zambezi_nlu_benchmark.jsonl` |
| Size | 821 assumptions from 657 questions |
| Topics | Maternal health, sexual and reproductive health, cervical cancer, neonatal health |
| Language | English |
| Annotators | Tafadzwa K Munzwa (Medical Doctor), Tariro F Munzwa (AI Engineer) |

See the [benchmark README](data/benchmarks/README.md) for the record format, labels, sources and suggested evaluation.

## Data format

**JSON.** Each file holds the dataset name, language, authors and license, followed by a list of 40 weekly entries with baby development, maternal changes, tips and a plan for the week.

**Combined JSONL.** `data/pregnancy/jsonl/combined_multilingual.jsonl` has one record per language per week (7 × 40 = 280 lines), ordered English, Bemba, Tonga, Nyanja, Lozi, Shona, Ndebele. Every record has the same fields, with English field names:

```json
{
  "language": "English",
  "week": 12,
  "baby_development": {
    "length": "3.15 inches (8 centimeters) long [cite: 419]",
    "weight": "1 ounce (about 28 grams) [cite: 419]",
    "summary": "The eyes move closer together ..."
  },
  "maternal_changes": {
    "body_changes": "Your healthcare provider can now feel your uterus ...",
    "tips": "Many women benefit from Kegel exercises ...",
    "plan": "Now is a great time to look at your diet. ..."
  }
}
```

A field is `null` where the source has no value, for example length and weight in the first weeks.

**Per-language JSONL.** Each `data/pregnancy/jsonl/dawamom_<language>.jsonl` file has one record per week (40 lines). A record is the weekly entry from that language's JSON file, unchanged, so it keeps the source's own field names and nesting. The English, Bemba and Tonga files use the English field names shown above. The other four use field names in their own language:

| Shared name | Shona | Ndebele | Nyanja | Lozi |
|---|---|---|---|---|
| `week` | `vhiki` | `iviki` | `sabata` | `sunda` |
| `baby_development` | `kukura_kwemwana` | `ukukhula_komntwana` | `kukula_kwa_mwana` | `kuhula_kwa_mbututu` |
| `length` | `urefu` | `ubude` | `utali` | `butelele` |
| `weight` | `uremu` | `isisindo` | `ulemera` | `buima` |
| `summary` | `pfupiso` | `isifingqo` | `pfupiso` | `pfupiso` |
| `maternal_changes` | `shanduko_kuna_amai` | `untshintsho_kuma` | `zosintha_kwa_mayi` | `linchincheho_kwa_mahe` |
| `body_changes` | `kushanduka_kwemuviri` | `untshintsho_emzimbeni` | `zosintha_za_thupi` | `linchincheho_za_mubili` |
| `tips` | `zvingabatsire` | `izixwayiso` | `malangizo` | `mikwa_yakumbweshafaza` |
| `plan` | `zvekuronga_pavhiki` | `okuhlelelwe_iviki` | `zakukonzekera` | `zakuitukiseza_sunda_ye` |

All seven per-language files use the same nesting as the combined file; only the field names differ. Use the combined file if you need one schema across languages.

The JSONL records do not carry the dataset name, authors or license. Those apply to every record and are given in this README and in the JSON files.

In the English, Bemba and Tonga files, text fields contain source markers of the form `[cite: N]`, which point to passages in the authors' source documents. Strip them before training or display if they are not wanted. The Shona, Ndebele, Nyanja and Lozi files have no markers.

In the six translated sets, `length` and `weight` are short metric values such as `"13.5cm"` or `"0.07kg"`, taken from the English figures for that week. They are filled only where that week's text in the language gives a size. The English file keeps the source wording in these fields.

**Cervical cancer FAQ.** One record per question-and-answer pair:

```json
{
  "id": 1,
  "audience": "layman",
  "question": "What is cervical cancer?",
  "answer": "Cervical cancer is a disease of the cervix, the lower part of the uterus that connects to the vagina. ..."
}
```

`audience` is `layman` for questions a member of the public might ask and `medical_professional` for clinical and programme questions.

**Multi-turn conversations.** One conversation per line:

```json
{
  "id": "sft_mt_a01",
  "messages": [
    {"role": "system", "content": "..."},
    {"role": "user", "content": "..."},
    {"role": "assistant", "content": "..."}
  ],
  "meta": { "...": "..." }
}
```

QnA single-exchange rows are one per line, with a `row_id`, a `source` and a `lang` beside `messages`:

```json
{
  "messages": [
    {"role": "system", "content": "..."},
    {"role": "user", "content": "..."},
    {"role": "assistant", "content": "..."}
  ],
  "source": "guides",
  "lang": "bemba",
  "row_id": "cervical-bemba-1"
}
```

The QnA multi-turn files use the same keys, with more than one user and assistant turn in `messages`.

## Loading

```python
import json

# One language
with open("data/pregnancy/jsonl/dawamom_english.jsonl", encoding="utf-8") as f:
    records = [json.loads(line) for line in f]

# All languages, then filter
with open("data/pregnancy/jsonl/combined_multilingual.jsonl", encoding="utf-8") as f:
    combined = [json.loads(line) for line in f]

shona = [r for r in combined if r["language"] == "Shona"]

# Cervical cancer FAQ, public-facing questions only
with open("data/cervical-cancer/faq/cervical_cancer-faq.jsonl", encoding="utf-8") as f:
    faq = [json.loads(line) for line in f]

public_faq = [r for r in faq if r["audience"] == "layman"]
```

Multi-turn conversations with the Hugging Face `datasets` library:

```python
from datasets import load_dataset

ds = load_dataset("json", data_files={
    "train": "data/conversations/multiturn/dawamom_train.jsonl",
    "validation": "data/conversations/multiturn/dawamom_val.jsonl",
    "test": "data/conversations/multiturn/dawamom_test.jsonl",
})
train = ds["train"].select_columns(["messages"])
```

QnA single-exchange rows, filtered to one language:

```python
from datasets import load_dataset

qna = load_dataset("json", data_files={
    "train": "data/question-answering/single-turn/train_single_turn.jsonl",
    "validation": "data/question-answering/single-turn/val_single_turn.jsonl",
})
bemba_train = qna["train"].filter(lambda r: r["lang"] == "bemba")
```

The QnA multi-turn files have a `.txt` extension, so read them as JSON Lines:

```python
import json

with open("data/question-answering/multi-turn/val_multi_turn.txt", encoding="utf-8") as f:
    qna_val_multi = [json.loads(line) for line in f if line.strip()]
```

## Intended use

This dataset is for research and for developing and evaluating NLP systems. It is not medical advice and should not be used to make decisions about an individual's care.

**Supported uses**

- Fine-tuning health information assistants for maternal health, SRH, cervical cancer and child health in the seven languages. The pregnancy information, the cervical cancer FAQ and the question-answering data were used to train Dawa Health's MedGemma adapters (see [Related models](#related-models)).
- Training conversational triage: asking follow-up questions, recognising danger signs and choosing a level of care, using the multi-turn conversations and their `triage`, `triage_path` and `red_flags` labels.
- Evaluating models: the multi-turn test split, the benchmark (whether a model notices and corrects a wrong assumption in a question), and the parallel pregnancy and FAQ sets for comparing one model across languages.
- Research on low-resource African languages: cross-lingual transfer, translation and Shona–English code-switching in a health setting.

**Intended users:** NLP and health-AI researchers, developers of health information tools for Zambia and Zimbabwe, and evaluators of such tools.

**Out-of-scope uses**

- Diagnosis, prescribing, dosing or any decision about an individual's care without a qualified health worker.
- Deploying a model trained on this data to the public without its own clinical and native-speaker review of the outputs, and without a route to human care for danger signs.
- Treating the conversation, benchmark or FAQ answers as current clinical guidance. Figures, services, fees and laws change; check them against current national guidelines. Legal and service statements in the multi-turn conversations (Zimbabwe and Zambia) were last reviewed on 22 December 2026.
- Reporting results on the benchmark or the test split after training on them.
- Attempting to identify, contact or profile any speaker or user behind the source data.

## Ethics, consent and privacy

- **Pregnancy information, cervical cancer FAQ and benchmark.** Written by the named authors from their professional knowledge and source documents. They contain no personal or patient data.
- **Multi-turn conversations.** 1,692 of the 1,729 conversations were simulated and 37 were written by hand; none is a recorded dialogue. Their openers come from three sources:
  - 964 are lightly cleaned transcriptions of recorded questions from ECHO, a DawaMom data source. The ECHO speakers acted out scenarios they were given; the recordings are not their own health histories. Speakers gave consent through a Google Form when they were onboarded, and each recording in [dawahealth/Zambezi_ECHO_v1](https://huggingface.co/datasets/dawahealth/Zambezi_ECHO_v1) records this in its `consent_given` field. The audio is gated on Hugging Face. The 31 speakers are identified in ECHO only by pseudonymous ids, p001 to p031, with no names or contact details. The transcriptions here carry only `echo.row_idx` (and for 31 rows `echo.clip_id`), never a speaker id.
  - 695 paraphrase situations in the seed bank, which summarises questions asked in threads on public Facebook pages. The seed bank stores short English summaries and anonymous thread, comment and page reference ids, not the posts or the posters' names.
  - 70 are written scenarios.
- **Question-answering data.** The `conversations` rows (146 training, 27 validation) are simulated user conversations, not conversations with real users.
- **Ethics review.** No ethics committee approval was sought, because the content is built from simulated scenarios: the ECHO speakers acted out given scenarios, and the conversations are simulated. None of it comes from patients' own records.
- **Contributions.** The [charter](CHARTER.md) does not accept personal, patient or user data of any kind, including de-identified conversations.
- **Sensitive content.** Some conversations cover suicidal thoughts, postnatal depression, intimate partner violence, sexual assault, termination of pregnancy and pregnancy in children. Read these in full before use; see the [multi-turn README](data/conversations/multiturn/README.md).
- **Place names.** Two ECHO openers named the speaker's town. The town was replaced with a general word ('muguta', in town) in the openers, the replies and the review notes. Hospitals and services are named only in general terms.

Report a privacy concern to developers@dawa-health.com.

## Limitations

- **Scope.** The pregnancy information covers the 40 weeks of pregnancy only. It is not a complete maternal or SRH health reference.
- **Topic gaps.** Not every locally important topic is covered in every language. For example, malaria prevention, HIV testing and preeclampsia were not found in the Bemba set.
- **Parallel, not identical.** Each language set was written by its own authors, so content and wording differ between languages. The sets are not sentence-aligned translations. The `length` and `weight` fields use the same figures in every language, but the text may give a figure in other units or as a range.
- **Question-and-answer data.** The pregnancy information is structured prose, not question-and-answer pairs. The benchmark is English only. The multi-turn conversations cover Shona–English and English only. The QnA folder has single-exchange rows in all seven languages, but English makes up 1,067 of its 1,865 training rows, and the `drafts` and `added_for_review` rows are English only.
- **Cervical cancer FAQ.** The answers are short summaries. Figures and guideline references in them, such as incidence statistics and screening intervals, reflect the sources available when they were written and may be out of date. Check them against current national guidelines before relying on them.
- **Multi-turn conversations.** Most are simulated rather than recorded, and all 1,729 are clinician reviewed. Do not read results on them as performance with real users. See the [multi-turn README](data/conversations/multiturn/README.md).
- **Question-answering data.** Rows have no review status field, and the validation and test multi-turn files hold rewritten assistant turns that differ from the conversation dataset. See [question-answering data](#question-answering-data) for the known issues.
- **Benchmark language.** The benchmark is English only and written for the Zambian care context.
- **No baseline results.** No model scores are published for the benchmark or the test split yet.
- **Expert authorship is not model validation.** A model trained on this data can still produce incorrect or unsafe health information. Its outputs need their own clinical and native-speaker review.

### Known issues in the current files

In December 2026 the six translated sets were checked against the translators' source documents. Shona, Ndebele, Nyanja and Lozi were rebuilt from those documents, so their files now hold the full source text. Tonga and Bemba were corrected in place. The following points remain.

- **Baby size in weeks 6 to 8.** The English app text that the translators worked from gives the baby's length as 19.05 mm in week 6, 2.54 cm in week 7 and a little over 2.54 cm in week 8. These are too large, and every translation copied them. All seven sets and the question-answering rows now give about 5 mm, 1.3 cm and 1.6 cm. The translators' documents still have the old figures.
- **Translated from English.** Some fields are empty in the source documents and were filled with translations of the English text:
  - Lozi: weeks 17 and 37 tips and one phrase in week 29, confirmed by a Lozi speaker.
  - Shona: week 37 tips.
  - Nyanja: week 1 plan, worded like the Nyanja week 2 plan.
  - Tonga: weeks 4 and 17 plan, week 23 baby summary, week 30 tips.
  - Bemba: week 30 tips and plan. The first sentence of the plan comes from the Bemba source.

  All but the Lozi text still need review by first-language speakers. None of this text has `[cite: N]` markers.
- **Empty fields.** The Shona baby summary is `null` in weeks 1 and 2, because the source has none. Tonga week 23 has no baby length or weight.
- **Tonga and Bemba are selections.** Like the English file, the Tonga and Bemba files hold sentences selected from their source documents, with `[cite: N]` markers. They leave out parts of the source, such as the opening paragraph of most weeks. The other four translated sets hold the full text, so their entries are longer.
- **Source wording kept.** Text follows the source documents, including spelling mistakes, run-together sentences and English terms. In Tonga week 16 the source gives 13.5 cm and 0.07 kg as the size of the uterus; these are the baby's figures, and the `length` and `weight` fields use them as such.
- **English fields.** English `length` and `weight` are free text with imperial and metric units, not the short metric values used in the other sets.

## Related models

The pregnancy information was used to train Dawa Health's MedGemma maternal health adapters:

- [dawahealth/medgemma-maternal-lora](https://huggingface.co/dawahealth/medgemma-maternal-lora) (v1)
- [dawahealth/medgemma-maternal-lora-v2](https://huggingface.co/dawahealth/medgemma-maternal-lora-v2) (v2)

Those adapters were also trained on cervical cancer FAQs, on question-and-answer pairs drawn from documents and on simulated user conversations (both in the [question-answering data](#question-answering-data) folder), and on a contraception question-and-answer set that is not part of this dataset and is not open source.

## Maintenance

**Maintainer.** Tafadzwa K Munzwa (MD), Dawa Health, is the main maintainer. Contact: developers@dawa-health.com.

**Where the dataset lives.** This repository, [Dawa-Health/zambezi-nlu](https://github.com/Dawa-Health/zambezi-nlu), is the single source of the data. Copies elsewhere may be out of date. Each version is published as a GitHub release.

**Reporting a problem.** Open a GitHub issue for errors in the data or documentation, such as a wrong clinical statement, a translation mistake or a broken file. If personal information has been published by mistake, do not open a public issue; email developers@dawa-health.com, and the information will be removed in a new release. See [CONTRIBUTING.md](CONTRIBUTING.md) for how to propose corrections and additions.

**Versions.** Versions are numbered MAJOR.MINOR:

- A **minor** version (1.1, 1.2) corrects or adds content without changing the file formats or field names.
- A **major** version (2.0) changes file formats, field names or the train/val/test split, and the changelog says how to move to it.

Every version is listed in the [changelog](#changelog). Older versions stay available as GitHub releases, so published results can always be traced to the data they used.

**What stays stable.** Within a major version, ids do not change, rows keep their split assignment in `split_manifest.json`, and the benchmark and test split are never used for training. New rows are added to a split without moving existing ones.

**Priorities.** Safety corrections to clinical content, privacy removals, and corrections from first-language speakers and clinicians are handled first, as set out in the [charter](CHARTER.md).

## Changelog

**1.1 (22 December 2026).** Released as Zambezi NLU. Changes since 1.0:

- **Added:** the cervical cancer FAQ in all seven languages (JSON and JSONL), including new Shona and Ndebele sets and a Tonga set converted from the translator's document; the 1,729 multi-turn conversations with a train/val/test split; the question-answering data; the benchmark; the charter, contributing guide and code of conduct.
- **Pregnancy information:** Shona, Ndebele, Nyanja and Lozi rebuilt from the translators' source documents; Tonga and Bemba corrected in place; the baby-size error in weeks 6 to 8 fixed in every language and in the question-answering rows; empty fields filled with translations awaiting review; dataset name set to "Zambezi NLU".
- **Multi-turn conversations:** clinician review of the 446 conversations with an AI protocol check (all 1,729 clinician reviewed, including all 449 emergency conversations); five conversations raised to emergency triage and then read in full by the clinician reviewer; four ECHO openers checked against the audio, one corrected; six further opener words resolved by a Shona-speaking reviewer, with two conversations partly rewritten where the original reading was wrong; town names removed from two openers; cervical screening intervals for women living with HIV aligned with WHO guidance in nine conversations; zumbani tea in pregnancy labelled "discourage" consistently, with five conversations reworded; lenacapavir PrEP described as available in pregnancy and breastfeeding; expressed-milk storage times aligned to 4 hours at room temperature and 4 days in the fridge; "kupisa muviri (fever)", left by an early find-and-replace, changed to "kupisa muviri" in 952 conversations, with verbs made to agree with kupisa (for example "kwadzikira", not "yadzikira"); blood in the stool moved from the go-now danger signs to "clinic today" in 66 conversations (kept as go now for babies under 2 months and with a swollen belly), following IMCI; swelling of both feet in children moved to the go-now signs in 13 conversations, following IMCI (severe malnutrition needs urgent referral); negative verb forms standardised to the -e ending (musageze, musaise, musashandise, musanwe, isadzoke) in 259 places across 180 conversations; all other negative "musa-" verb forms then standardised to the -e ending in the same way (for example musamirire, musamupe) in 1,777 places across 835 conversations; "maseru" (cells) corrected to "masero" in 28 places across 15 conversations; "oga oga" (each) corrected to the agreeing form (ega ega, yega yega, dzega dzega) in 55 places across 46 conversations; male circumcision worded "kuchecheudzwa kwevarume" in 3 conversations; genital warts worded "mhopo dzekusikarudzi" (was "mazhamba", "njiri", "mavhaka", "mavhinga" or English "warts") in 17 places across 10 conversations; home salt-sugar solution allowed only with the recipe a nurse taught when ORS is not available; Shona wording for blurred vision and difficult breathing standardised in assistant turns of 21 conversations; review notes restored after a find-and-replace error that had changed "check" to "Confirmed".
- **Documentation:** authors' qualifications, ECHO source and licence, intended use, ethics and privacy, maintenance, and this changelog.

**1.0 (26 August 2025).** First release as the DawaMom NLP datasets: week-by-week pregnancy information in English, Shona, Ndebele, Nyanja, Tonga, Bemba and Lozi.

## License

Copyright 2026 Dawa Health.

This work is licensed under the [Creative Commons Attribution 4.0 International License (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/). You may share and adapt the dataset and the benchmark for any purpose, including commercially, provided you give appropriate credit, link to the license, and indicate if changes were made. See the [LICENSE](LICENSE) file for the full text.

The license covers the ECHO transcriptions used in the multi-turn conversations. It does not cover the ECHO audio, which is published separately on Hugging Face under its own terms.

## Contributing

Corrections and additions are welcome, especially from first-language speakers and clinicians. Open an issue or pull request on this repository, or email developers@dawa-health.com. Contributions are accepted under the same CC BY 4.0 license. Only contribute material you have the right to share, and never include personal or patient information.

## Citation

Munzwa, T. K., et al. (2026). *Zambezi NLU: Multilingual Maternal & SRH Health Dataset* (Version 1.1) [Data set]. Dawa Health. https://github.com/Dawa-Health/zambezi-nlu. CC BY 4.0.

```bibtex
@dataset{zambezi_nlu_2026,
  author    = {Munzwa, T. K. and others},
  title     = {Zambezi NLU: Multilingual Maternal & SRH Health Dataset},
  year      = {2026},
  publisher = {Dawa Health},
  version   = {1.1},
  url       = {https://github.com/Dawa-Health/zambezi-nlu},
  license   = {CC-BY-4.0},
  note      = {Multilingual maternal health dataset covering seven African languages}
}
```
