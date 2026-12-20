# Maternal, women's, SRH and child health: multi-turn conversations

1,729 multi-turn conversations (3 to 15 exchanges each) for fine-tuning a health information assistant for women and families who speak Shona, English, or a mix of both. The model covers pregnancy and birth, women's health, sexual and reproductive health (SRH), and children's health. It is not a doctor and cannot examine anyone.

This README covers the multi-turn file and its train/val/test split. The single-exchange drafts, the seed bank and the de-identification tooling are described in the pilot README.

## Files

| File | What it is | Use for training? |
|---|---|---|
| `dawamom_multiturn_threads.jsonl` | All 1,729 conversations, one per line. | Source of truth |
| `dawamom_train.jsonl` | 1,383 rows (80.0%) | Yes |
| `dawamom_val.jsonl` | 173 rows (10.0%) | Validation only |
| `dawamom_test.jsonl` | 173 rows (10.0%) | Final evaluation only |
| `split_manifest.json` | `id` to `train` / `val` / `test`. This file defines the split. | n/a |
| `make_split.py` | Builds the splits from the full file. | n/a |

The three split files together contain every row exactly once. If you edit a row, edit it in the full file and regenerate the splits from the manifest. Do not edit the split files by hand.

## Row format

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

- Every row starts with the same system prompt, then alternates `user`, `assistant`. An exchange is one user turn plus one assistant turn.
- Use the same system prompt at inference. Compute loss on assistant turns only.
- Assistant turns use Markdown (bold, bullet lists).

```python
from datasets import load_dataset
ds = load_dataset("json", data_files={"train": "dawamom_train.jsonl",
                                      "validation": "dawamom_val.jsonl",
                                      "test": "dawamom_test.jsonl"})
train = ds["train"].select_columns(["messages"])
```

## What's in the dataset

| | Count |
|---|---|
| Language | 1,253 Shona–English mix (`sn-en`), 476 English (`en`) |
| Exchanges per conversation | 3 to 15; length band 612 short, 840 medium, 277 long |
| Opener source | 964 ECHO transcriptions, 695 seed paraphrases, 70 scenarios |
| Triage reached | 679 `routine_clinic`, 444 `emergency`, 245 `self_care`, 233 `same_day_clinic`, 128 `info_only` |
| Danger signs (`red_flags` not empty) | 837 |
| `meta.country` | 1,406 `any`, 244 `ZW`, 79 `ZM` |
| Authoring | 1,692 `simulated_in_session`, 31 `hand_written`, 6 `hand_written_anchor` |
| Clinician reviewed | 22 |
| AI protocol check present | 446 (442 pass, 4 not checkable) |

There are 25 topics. The largest are antenatal care (211), child illness (149), pregnancy discomforts (121), SRH screening (113) and newborn (111). Ids starting `sft_mt_` are the 37 hand-written examples (6 anchors, 31 others); ids starting `sft_gen_` are simulated.

## `meta` fields

| Field | Meaning |
|---|---|
| `language`, `shape`, `exchanges`, `length_band` | Language, always `multi_turn`, exchange count, short / medium / long |
| `topic`, `stage` | Topic area and life stage (for example `trimester_3`, `postpartum`, `infant`, `child_any`) |
| `red_flags` | Danger signs present in the conversation |
| `triage` | Highest level reached: `self_care`, `info_only`, `routine_clinic`, `same_day_clinic`, `emergency` |
| `triage_path` | Triage level at each point of the conversation, in order (1 to 15 steps) |
| `remedies` | Home remedies or practices mentioned, each labelled (`recommended`, `discourage`, `harmless_unproven`) |
| `seed_ids`, `source_threads` | Seed-bank situations and Facebook threads the conversation was built from. Empty for ECHO and scenario rows without a seed. |
| `echo` | For ECHO openers: `row_idx` in the ECHO recordings and how the opener was used (`first_user_turn_lightly_cleaned`). 31 rows also carry a `clip_id`. |
| `opener_source` | `echo_transcription`, `seed_paraphrase` or `scenario` |
| `country` | `any` unless the advice depends on national services, law or phone numbers (`ZW`, `ZM`) |
| `authoring` | `simulated_in_session`, `hand_written`, `hand_written_anchor` |
| `status`, `clinician_reviewed`, `language_reviewed` | Review state flags. See "Review status" below. |
| `review_note` | What a clinician, lawyer or editor should check (625 rows) |
| `protocol_check` | AI check against national guidelines (446 rows): `result`, `protocol`, `note`, `group`, `severity`, `method`, plus `previous`, `corrected` and `rechecked` where a row was corrected |
| `replaces` | Always `null` in this file |

## Train / val / test split

**Method.** `make_split.py` assigns whole groups to a split, where a group is every conversation that shares a seed id. It stratifies on opener source, language and triage level, then runs a local search that swaps groups between splits to tighten the balance on every `meta` field listed below.

**Why group by seed.** 453 seed ids are shared across rows (up to 4 conversations per seed). Splitting them apart would put near-duplicate openers in both train and test. The result has zero seed overlap across the three splits. ECHO `row_idx` values are unique per row, so they can't leak.

**Balance.** All values are share of each category's rows in train / val / test.

| Field | Value | n | Train | Val | Test |
|---|---|---|---|---|---|
| Opener source | ECHO | 964 | 80.1% | 10.0% | 10.0% |
| | seed paraphrase | 695 | 79.7% | 10.2% | 10.1% |
| | scenario | 70 | 81.4% | 8.6% | 10.0% |
| Language | `sn-en` | 1,253 | 80.0% | 10.1% | 10.0% |
| | `en` | 476 | 80.0% | 9.9% | 10.1% |
| Triage | `emergency` | 444 | 80.2% | 9.9% | 9.9% |
| | `same_day_clinic` | 233 | 79.8% | 9.9% | 10.3% |
| Country | ZW | 244 | 79.9% | 10.2% | 9.8% |
| | ZM | 79 | 82.3% | 10.1% | 7.6% |

**Known imbalances.** These are small categories or categories concentrated on a few shared seeds, which move as blocks:

- Topic `srh_hiv` (51 rows): 67% / 26% / 8%.
- Topic `srh_contraception` (96): 74% / 9% / 17%.
- Topic `pregnancy_loss` (44): 75% / 14% / 11%.
- The 37 hand-written examples: the 6 anchors split 4 / 2 / 0 and the other 31 split 28 / 0 / 3.
- `preconception` (5 rows) and `any` (1 row) stages are train-only.

Report test results by topic and language, and treat topic-level scores for the categories above with caution.

**Adding or revising rows.** The manifest defines the split. Rerunning `make_split.py` after the data changes will move rows between splits, which can put conversations you already trained on into test. When you add rows, assign only the new ones and leave existing assignments unchanged. Keep rows that share a seed in the same split.

**Rebuilding.**

```bash
python3 make_split.py   # reads the full file, writes the three splits and split_manifest.json
```

Needs `numpy` and `scikit-learn`. The script has the input path hard-coded at the top; edit `SRC`.

## Review status

- **Clinician review:** only 22 conversations have `clinician_reviewed: true`. The rest are drafts that have not been checked by a clinician, even though `status` is `final` on every row.
- **Language review:** `language_reviewed` is `true` on all 1,729 rows. Confirm what this flag means for the simulated rows before relying on it for Shona wording.
- **AI protocol check:** 446 rows were checked against Zambian national guidelines (UTH/UNZA OB/GYN Protocols 2014, Livingstone Central Hospital 2020, MoH Zambia Paediatric Protocols 2024, Zambia Standard Treatment Guidelines 6th edition 2025). This is an AI check, not a clinician review. The method is stated in each `protocol_check.method`.
- **Reviewer flags:** 49 `review_note` fields contain a `reviewer flag:` that a clinician or native speaker should resolve.
- **Fast-changing facts:** injectable PrEP availability (lenacapavir began in Zambia in December 2025 and in Zimbabwe in February 2026 at selected sites), antenatal fees, and labour-law points. Recheck these before release.
- **Sensitive rows to read in full:** suicidal thoughts and postnatal depression (mental-health clinician), and intimate partner violence and sexual assault (GBV service).

## Scope and limitations

- The system prompt names Shona and English only. There is no Ndebele, Bemba, Nyanja, Tonga or Lozi in this file.
- 79 rows depend on Zambian services and 244 on Zimbabwean ones; the rest are country-neutral. The assistant should not state phone numbers or local service details that are not in the training rows.
- The assistant is for information and triage, not diagnosis. Dosing for children, prescription medicines and anything needing examination go to a clinic.
- Most conversations are simulated from real questions, not recorded dialogues. Do not read results on this data as performance with real users.

## Source data licenses

ECHO Readings (the source of the 964 echo_transcription openers): dawahealth/Zambezi_ECHO_v1 on Hugging Face, published by Dawa Health. It is a gated Shona–English code-switching speech dataset of maternal-health questions (audio plus transcriptions). The echo.row_idx and echo.clip_id fields in this dataset refer to it.

License: the dataset card text says Attribution-ShareAlike 4.0 (CC BY-SA 4.0), subject to the gated-access Terms and Conditions. The Hugging Face license tag on the dataset page reads cc-by-nc-sa-4.0 (NonCommercial). TODO: confirm which is correct before release. NonCommercial would limit commercial use of this dataset as well.
DOI: 10.57967/hf/12316. Cite it, and the revision you used, when you use the 964 ECHO-derived rows.
Row indexes: public Zambezi_ECHO_v1 has 468 rows, but echo.row_idx here runs from 0 to 964, and 496 rows use an index of 468 or higher. TODO: state which ECHO version or export row_idx refers to, so users can look up a row.
bibtex

@misc{echo_recordings,
  title     = {Zambezi_ECHO_v1},
  author    = {Dawa Health},
  year      = {TODO},
  publisher = {Hugging Face},
  doi       = {10.57967/hf/12316},
  url       = {https://huggingface.co/datasets/dawahealth/Zambezi_ECHO_v1}
}

ShareAlike may apply to this dataset, because those 964 conversations open with a lightly cleaned ECHO transcription. Check with the ECHO data owners, or a lawyer, whether the license must carry over to this release. Also check whether the gated-access terms allow redistributing text derived from the recordings in a public repository.
