# Maternal, women's, SRH and child health: multi-turn conversations

1,729 multi-turn conversations (3 to 15 exchanges each) for fine-tuning a health information assistant for women and families who speak Shona, English, or a mix of both. The model covers pregnancy and birth, women's health, sexual and reproductive health (SRH), and children's health. It is not a doctor and cannot examine anyone.

This README covers the multi-turn conversations and their train/val/test split. The single-exchange drafts and the de-identification tooling are described in a separate pilot README, which is not part of this repository.

## Files

| File | What it is | Use for training? |
|---|---|---|
| `dawamom_train.jsonl` | 1,383 rows (80.0%) | Yes |
| `dawamom_val.jsonl` | 173 rows (10.0%) | Validation only |
| `dawamom_test.jsonl` | 173 rows (10.0%) | Final evaluation only |
| `split_manifest.json` | `id` to `train` / `val` / `test`. This file defines the split. | n/a |
| `make_split.py` | Builds the splits from the full file of 1,729 conversations, which is not in this repository. The three split files together hold every conversation. | n/a |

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
| Triage reached | 679 `routine_clinic`, 448 `emergency`, 245 `self_care`, 229 `same_day_clinic`, 128 `info_only` |
| Danger signs (`red_flags` not empty) | 837 |
| `meta.country` | 1,405 `any`, 245 `ZW`, 79 `ZM` |
| Authoring | 1,692 `simulated_in_session`, 31 `hand_written`, 6 `hand_written_anchor` |
| Clinician reviewed | 524 (all 448 emergency) |
| AI protocol check present | 446 (442 pass, 4 not checkable), all clinician reviewed |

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
| `echo` | For ECHO openers: `row_idx` in Zambezi_ECHO_v1 (965 rows) and how the opener was used (`first_user_turn_lightly_cleaned`). 31 rows also carry a `clip_id`. |
| `opener_source` | `echo_transcription`, `seed_paraphrase` or `scenario` |
| `country` | `any` unless the advice depends on national services, law or phone numbers (`ZW`, `ZM`) |
| `authoring` | `simulated_in_session`, `hand_written`, `hand_written_anchor` |
| `status`, `clinician_reviewed`, `language_reviewed` | Review state flags. See "Review status" below. |
| `review_note` | What a clinician, lawyer or editor should check (625 rows) |
| `protocol_check` | AI check against national guidelines (446 rows): `result`, `protocol`, `note`, `group`, `severity`, `method`, plus `previous`, `corrected` and `rechecked` where a row was corrected, and `clinician_review` with the date a clinician reviewed the row against the protocols |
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
| Triage | `emergency` | 448 | 80.1% | 10.0% | 9.8% |
| | `same_day_clinic` | 229 | 79.9% | 9.6% | 10.5% |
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

Needs `numpy` and `scikit-learn`. The script has the input path hard-coded at the top; edit `SRC`. To rebuild the full file, concatenate the three split files.

## Review status

- **Clinician review:** 524 conversations have `clinician_reviewed: true`. These are the 446 rows with an AI protocol check, which a clinician reviewed against the protocols on 22 December 2026, 14 other rows reviewed earlier, 4 rows raised to emergency triage and then read in full on 22 December 2026, and 60 rows read in full in a batch review on 22 December 2026. All 448 emergency conversations are clinician reviewed. The other 1,205 rows are drafts that have not been checked by a clinician, even though `status` is `final` on every row.
- **Language review:** `language_reviewed` is `true` on all 1,729 rows. Confirm what this flag means for the simulated rows before relying on it for Shona wording. Shona wording added or changed during the 22 December 2026 review (cleft lip, zumbani and "kuchekwa" rewrites, and corrected opener words) was checked by a Shona-speaking reviewer.
- **AI protocol check:** 446 rows were checked against Zambian national guidelines (UTH/UNZA OB/GYN Protocols 2014, Livingstone Central Hospital 2020, MoH Zambia Paediatric Protocols 2024, Zambia Standard Treatment Guidelines 6th edition 2025). The check was made by AI, and a clinician then reviewed all 446 rows against the same protocols (`protocol_check.clinician_review`). The AI method is stated in each `protocol_check.method`.
- **Review-note wording:** an earlier find-and-replace had changed "check" to "Confirmed" in 239 review notes and 9 remedy names, so open requests read as if done. This was reversed on 22 December 2026, checked against the pre-change pipeline files. The `protocol_check.note` fields still quote the damaged words they reported at the time; the conversation text itself is clean.
- **Reviewer flags:** No `review_note` field contains an open `reviewer flag:`: all flags were resolved on 22 December 2026, by the clinician reviewer, a Shona-speaking reviewer, or a check of the law online (Zimbabwe labour law and birth registration), and each closed note ends with a dated entry. On the clinician-reviewed rows, the other flags and the items each `review_note` asked a reviewer to confirm were closed on 22 December 2026, and each note ends with a dated entry saying so. Legal, policy and service points on 13 of those rows (GBV service numbers, school re-entry policy, social welfare practice, labour law, Zambian and Zimbabwean law on termination and on sexual relations with children) were then checked in a separate legal review on 22 December 2026: the Musasa helpline numbers, Zimbabwe nursing breaks and the 2024 age-of-consent law were verified online and the text made specific, and the remaining general statements were confirmed by the maintainer. Legal statements reflect the law as reviewed on 22 December 2026; laws change, so check them against current law before relying on them.
- **Fast-changing facts:** injectable PrEP availability (lenacapavir began in Zambia in December 2025 and in Zimbabwe in February 2026 at selected sites), antenatal fees, and labour-law points. Recheck these before release.
- **Sensitive rows to read in full:** suicidal thoughts and postnatal depression (mental-health clinician), and intimate partner violence and sexual assault (GBV service).

## Scope and limitations

- The system prompt names Shona and English only. There is no Ndebele, Bemba, Nyanja, Tonga or Lozi in this file.
- 79 rows depend on Zambian services and 244 on Zimbabwean ones; the rest are country-neutral. The assistant should not state phone numbers or local service details that are not in the training rows.
- The assistant is for information and triage, not diagnosis. Dosing for children, prescription medicines and anything needing examination go to a clinic.
- Most conversations are simulated from real questions, not recorded dialogues. Do not read results on this data as performance with real users.

## Source data licenses

ECHO (the source of the 964 echo_transcription openers) is a DawaMom data source. Dawa Health publishes the recordings as an audio speech-recognition (ASR) dataset on Hugging Face, [dawahealth/Zambezi_ECHO_v1](https://huggingface.co/datasets/dawahealth/Zambezi_ECHO_v1): a gated Shona–English code-switching speech dataset of maternal-health questions (audio plus transcriptions). The echo.row_idx and echo.clip_id fields in this dataset refer to it.

License: Dawa Health, which owns ECHO, releases the ECHO transcriptions used in this dataset under CC BY 4.0, the license of this repository. The ECHO audio is not part of this release. It stays on Hugging Face under that dataset's own license and gated-access terms.
DOI: 10.57967/hf/12316. Cite it, and the revision you used, when you use the 964 ECHO-derived rows.
Row indexes: echo.row_idx is the row's position (0 to 964) in Zambezi_ECHO_v1, which has 965 rows. Each of the 964 ECHO openers uses a different row; only row 592 is not used. Every opener can be looked up on Hugging Face by its row_idx.
bibtex

@misc{echo_recordings,
  title     = {Zambezi_ECHO_v1},
  author    = {Dawa Health},
  year      = {2026},
  publisher = {Hugging Face},
  doi       = {10.57967/hf/12316},
  url       = {https://huggingface.co/datasets/dawahealth/Zambezi_ECHO_v1}
}

