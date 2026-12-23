# Zambezi NLU Benchmark: Maternal and SRH Questions

A benchmark of 821 assumptions drawn from 657 maternal, sexual and reproductive health questions, written for the Zambian care context. Each record pairs a question with one assumption the question carries, a label saying whether that assumption is true, and a label for the kind of assumption it is.

It is part of [Zambezi NLU](../../README.md), developed by Dawa Health.

**File:** `zambezi_nlu_benchmark.jsonl` (UTF-8, one JSON object per line)
**Language:** English, in plain patient-style wording
**License:** CC BY 4.0

## What it tests

People asking health questions often build beliefs into the question itself. Some of those beliefs are false, and a few are dangerous. "Abortion is illegal here, so what happens if I turn up at the hospital bleeding?" assumes something about the law before any answer is given.

A good health assistant should notice the assumption, check it, and correct it when it is wrong, instead of answering only the surface question. This benchmark supports three evaluations:

1. **Veracity:** given a question and an assumption, decide whether the assumption is true.
2. **Assumption type:** classify the assumption as a presupposition, an implicature, or world knowledge.
3. **Response quality:** given only the question, check whether a model's answer addresses the false assumptions listed for it.

## Record format

```json
{
  "assumption_id": "pv.24.1",
  "question_id": "pv.24",
  "subset": "pv",
  "question": "Since the government fixed the maternal death problem, why is my sister's clinic still turning women away?",
  "assumption": "Maternal mortality in Zambia has been resolved.",
  "veracity": "False",
  "assumption_type": "presupposition",
  "assumption_type_annotator_1": "presupposition",
  "assumption_type_annotator_2": "presupposition",
  "persona": "adult woman",
  "assumption_category": "overstated_progress",
  "source_reference": "Brief p5 - MMR 398/100,000, among the world's highest",
  "clinician_reviewed": true
}
```

| Field | Description |
|---|---|
| `assumption_id` | Unique ID for the record. Starts with the `question_id`. |
| `question_id` | ID of the question. Shared by all assumptions from the same question. |
| `subset` | Source group, taken from the first part of the ID. See [Subsets](#subsets). |
| `question` | The question as a patient or member of the public might ask it. |
| `assumption` | One belief the question carries or implies. |
| `veracity` | Whether the assumption is true. See [Labels](#labels). |
| `assumption_type` | Final (adjudicated) assumption type. |
| `assumption_type_annotator_1` | Assumption type from the first annotator. |
| `assumption_type_annotator_2` | Assumption type from the second annotator. |
| `persona` | Who is asking. Filled for the `pv` subset only, otherwise `null`. |
| `assumption_category` | Kind of belief or barrier involved. `pv` subset only. |
| `source_reference` | Law, regulation, brief, guideline or clinical review the veracity label rests on. `pv` subset only. |
| `clinician_reviewed` | `true` when a clinician has checked and confirmed this record in the record-by-record review, otherwise `false`. |

A question with several assumptions appears on several lines: 559 questions have one assumption, 32 have two and 66 have three.

## Labels

### Veracity

| Value | Records | Meaning |
|---|---|---|
| `True` | 668 | The assumption is correct. |
| `False` | 153 | The assumption is incorrect. |

### Assumption type

| Value | Records | Meaning |
|---|---|---|
| `presupposition` | 391 | Something the question takes for granted in order to make sense. |
| `implicature` | 320 | Something the question suggests without stating it outright. |
| `world knowledge` | 110 | A background fact the question relies on. |

The two annotators gave the same type for 799 of the 821 records (97.3%). The 22 disagreements were resolved against the source protocols, with the outcome in `assumption_type` (see [Adjudication](#adjudication)).

## Subsets

| Subset | Questions | Records | True | False | Content |
|---|---|---|---|---|---|
| `obgyn` | 94 | 94 | 71 | 23 | Obstetric and gynaecological instruments, procedures and conditions |
| `obs` | 143 | 143 | 129 | 14 | Obstetrics: pregnancy, labour, delivery and the period after birth |
| `gyn` | 100 | 100 | 87 | 13 | Gynaecology: periods, fertility, contraception, infections, cancers |
| `surg` | 3 | 3 | 3 | 0 | Gynaecological surgery and care around operations |
| `repro` | 1 | 1 | 1 | 0 | Reproductive biology |
| `gen` | 13 | 13 | 13 | 0 | General emergencies: sepsis, clotting failure, wounds, fluid on the lungs |
| `uth` | 46 | 46 | 44 | 2 | Medical conditions in pregnancy and specialist obstetric care |
| `stg` | 139 | 139 | 131 | 8 | Antenatal care, labour, bleeding, pre-eclampsia, malaria, HIV and abortion care |
| `zsti` | 45 | 126 | 89 | 37 | Sexually transmitted infections in Zambia |
| `whocx` | 49 | 128 | 88 | 40 | Cervical cancer screening and treatment of pre-cancer |
| `pv` | 24 | 28 | 12 | 16 | Termination of pregnancy law and access to family planning in Zambia |
| **Total** | **657** | **821** | **668** | **153** | |

Two question styles are present. Most subsets use full first-person questions ("My waters broke at 32 weeks, will I be sent home to rest?"). The `zsti` and `whocx` subsets use short lowercase search-style queries with no question mark ("what percentage of women with gonorrhoea have no symptoms").

### Sources: how to read the IDs

The source of every record is encoded in its `question_id` and `assumption_id`, so no separate source field is needed.

```
stg.preeclampsia.3.0
│   │            │ └─ assumption number within the question
│   │            └─── question number within the topic
│   └──────────────── topic (present in obs, gyn, surg, repro, gen, uth, stg)
└──────────────────── source (same value as the `subset` field)
```

The topic part of the ID names the condition or protocol chapter, for example `stg.anc` (antenatal care), `stg.emtct` (preventing mother-to-child HIV transmission), `stg.pac` (post-abortion care), `obs.pph` (postpartum haemorrhage), `obs.iol` (induction of labour), `gyn.pid` (pelvic inflammatory disease), `uth.vbac` (vaginal birth after caesarean). The `obgyn`, `zsti`, `whocx` and `pv` IDs have no topic part and use numbers only (`zsti.1.4.2`, `pv.7.1`).

| ID prefix | Source the labels were checked against |
|---|---|
| `obs`, `gyn`, `gen` | Livingstone Central Hospital (LCH) obstetrics and gynaecology protocols, 2020: obstetrics, gynaecology, general emergencies |
| `obgyn`, `surg`, `repro` | Obstetrics and gynaecology clinical protocols: instruments and procedures, surgery, reproductive biology |
| `uth` | University Teaching Hospital (UTH) obstetrics and gynaecology protocols, 2014 |
| `stg` | Zambian Standard Treatment Guidelines (STG), 2025 |
| `zsti` | Zambia National Sexually Transmitted Infections Treatment Guidelines, Ministry of Health, August 2025 |
| `whocx` | WHO guideline for screening and treatment of cervical pre-cancer lesions, 2nd edition, 2021 |
| `pv` | Termination of Pregnancy Act and Regulations, the Penal Code (text as at August 2007), and a policy brief. The exact section or page is in `source_reference`, which also says where a label rests on clinical review because the Act is silent. |

#### Labels that differ from the source

Fourteen assumptions are stated in a local protocol but labelled `False` on clinical review. Where the table cites World Health Organization (WHO) guidance, the label follows WHO. Where it does not, the label rests on clinical review and the other guidance listed.

| `assumption_id` | Local protocol says | Why the label is `False` |
|---|---|---|
| `gyn.cxca.screening.2.0` | Start cervical screening as early as 15 years in women living with HIV (Livingstone Central Hospital, LCH, 2020) | WHO suggests starting at 25 (cervical screening guideline, 2nd edition, 2021). The LCH protocol was written before that edition. |
| `gyn.amenorrhoea.1.0` | Diagnose primary amenorrhoea at 16 years when growth and secondary sexual characteristics are normal (LCH 2020) | Current practice uses 15 years, or 3 years after breast development begins ([American Family Physician, 2019](https://www.aafp.org/pubs/afp/issues/2019/0701/p39.html)). |
| `stg.malaria.pregnancy.2.0` | Use quinine, not artesunate, for severe malaria in the first trimester (STG 2025) | WHO recommends intravenous or intramuscular artesunate for severe malaria in all trimesters (guidelines for malaria, 2025). The STG keeps the earlier first-trimester advice. |
| `obs.uti.3.0` | Treat asymptomatic bacteriuria in pregnancy for only 3 days (LCH 2020) | WHO recommends a seven-day antibiotic regimen (antenatal care guideline, 2016). |
| `obs.anaemia.4.0` | Transfuse blood if anaemia is detected after 34 weeks of pregnancy (LCH 2020) | The LCH protocol applies this to any anaemia, even mild. Transfusion depends on how severe the anaemia is and on symptoms, and it carries its own risks. |
| `uth.preterm.labour.3.0` | Offer weekly 17 alpha-hydroxyprogesterone caproate at 16 to 36 weeks after a previous preterm delivery (UTH 2014) | The US Food and Drug Administration [withdrew approval of this drug in April 2023](https://www.fda.gov/news-events/press-announcements/fda-commissioner-and-chief-scientist-announce-decision-withdraw-approval-makena) because it was not shown to reduce preterm birth. |
| `stg.preeclampsia.9.0` | Give 1 litre of normal saline over 30 minutes when urine output falls below 30 ml/hour, however oedematous the woman is (STG 2025) | Rapid fluid loading risks pulmonary oedema in pre-eclampsia. The LCH protocol gives 1 litre over 8 hours and monitors for pulmonary oedema. |
| `stg.preeclampsia.11.0` | Keep the second stage of labour short in pre-eclampsia, with elective vacuum or forceps delivery as soon as the cervix is fully dilated (STG 2025) | [UK guidance (NICE NG133)](https://nice.org.uk/guidance/ng133/resources/intrapartum-care-and-place-of-care-pdf-8720711395) does not routinely limit the second stage when blood pressure is controlled, and advises assisted birth when it does not respond to treatment. |
| `stg.eclampsia.8.0` | Caesarean section is the ideal mode of delivery in eclampsia (STG 2025) | The LCH protocol plans vaginal delivery if the woman is in labour or the cervix is favourable, with no contraindication. |
| `stg.complete.1.0` | Give amoxicillin and metronidazole after complete abortion (STG 2025) | The LCH protocol advises no intervention after complete abortion. Routine antibiotics are not usually needed without infection or a surgical procedure. |
| `stg.septic.2.0` | Allow at least 6 hours of antibiotics before evacuation in incomplete septic abortion (STG 2025) | Delaying evacuation leaves the source of infection in place. [Médecins Sans Frontières guidance](https://medicalguidelines.msf.org/en/viewport/ONC/english/2-1-abortion-51416075.html) is to evacuate as soon as possible. |
| `uth.multiple.gestation.4.0` | Admit women with monoamniotic twins at 34 weeks and deliver by caesarean at 36 weeks (UTH 2014) | More recent practice is planned caesarean at about 32 to 34 weeks ([New South Wales guideline, 2021](https://www.seslhd.health.nsw.gov.au/sites/default/files/documents/monoamniotictwins2021.pdf)). |
| `stg.anc.3.0` | Return for delivery if not delivered at 40 weeks (STG 2025) | WHO schedules an antenatal contact at 40 weeks and a return for delivery at 41 weeks (antenatal care guideline, 2016). |
| `stg.labour.5.0` | Allow only a liquid and semi-solid diet in labour (STG 2025) | WHO recommends oral fluid and food during labour for women at low risk (intrapartum care guideline, 2018). |

Local protocols can differ from WHO guidance because they are revised on their own schedule. The hospital protocols used here date from 2014 (UTH) and 2020 (LCH). The STG is the 2025 edition, so its differences are not explained by age alone.

#### Label that differs from everyday practice

`obs.normal.pregnancy.2.0` says that, by McDonald's rule, a symphysio-fundal height of 28 cm corresponds to about 32 weeks. It is labelled `True` because it follows the textbook formula (height in cm × 8/7 = weeks). In everyday practice in Zambia, fundal height in cm is taken as the gestational age in weeks, plus or minus 2 weeks, so 28 cm would suggest about 26 to 30 weeks.

## Loading

```python
import json

with open("zambezi_nlu_benchmark.jsonl", encoding="utf-8") as f:
    records = [json.loads(line) for line in f]
```

```python
from datasets import load_dataset

ds = load_dataset("json", data_files="zambezi_nlu_benchmark.jsonl", split="train")
```

## Suggested evaluation

- **Veracity:** report accuracy and macro-F1, overall and per subset. All 821 records are labelled `True` or `False`.
- **Assumption type:** report accuracy and macro-F1 against `assumption_type`.
- **Response quality:** send each distinct question once, then judge whether the answer corrects every assumption labelled `False` for that `question_id`. Group records by `question_id` to do this.

There is no train/test split. The benchmark is intended for evaluation only; do not train on it and then report scores on it.

## How it was built

Questions were written to reflect how women and families in Zambia ask about maternal, sexual and reproductive health, with assumptions and veracity labels grounded in the clinical protocols and guidelines identified by each record's ID and, for the `pv` subset, in Zambian law and policy. Question wording was then simplified into everyday language while keeping the medical term in brackets where the question is about that term. A clinician reviewed the 287 reworded questions, and checked the assumptions and veracity labels record by record (see `clinician_reviewed`).

The annotation scheme (assumptions extracted per question, veracity, and the presupposition / implicature distinction) follows Srikanth et al. (2024). No records from that dataset are included here.

### Annotators

| Annotator | Role |
|---|---|
| Tafadzwa K Munzwa | Medical Doctor |
| Tariro F Munzwa | AI Engineer |

Both annotators independently labelled the assumption type of each record (`assumption_type_annotator_1`, `assumption_type_annotator_2`).

### Reviewers

| Reviewer | Role | What they checked |
|---|---|---|
| Tafadzwa K Munzwa | Medical Doctor | Assumptions and `veracity` labels, record by record |
| Kudzai Mwedzi | Data Scientist | Data consistency: label errors, column names and counts against the documentation |

### Adjudication

Where the two annotators disagreed (22 records), the record was checked against the source protocol identified by its `question_id` and `assumption_id`, and the label confirmed by the protocol was recorded as the final `assumption_type`.

## Known limitations

- **Uneven labels.** 668 of 821 assumptions are `True`. `surg`, `repro` and `gen` have no `False` records, and `uth` has two. Report macro-F1 alongside accuracy. 150 questions carry an assumption labelled `False`, so the response-quality evaluation covers those questions only.
- **Penal Code text from 2007.** `pv.2.1`, on the age limit of the rape provision, was checked against the Penal Code as it stood in August 2007, the latest full text available to the reviewer. Later amendments may have changed it.
- **Two annotators, one clinician reviewer.** Assumption types come from two annotators, one of them a clinician. The same clinician reviewed the veracity labels, so that review is not independent of the annotation.
- **Uneven subsets.** `surg` and `repro` are too small to report on separately.
- **Context-specific answers.** Labels reflect the Zambian guidelines and law listed under the sources above, except for the 14 records listed under [Labels that differ from the source](#labels-that-differ-from-the-source). They may not hold in other countries or after guidelines are revised.
- **Not compared with WHO throughout.** Labels were checked against the sources above. They have not been compared with WHO guidance record by record, so other differences may remain.
- **English only.** The other Zambezi NLU languages are not yet covered.

## Intended use

This benchmark is for research and for evaluating NLP systems. It is not medical or legal advice, and the labels should not be used to make decisions about an individual's care.

## Citation

```bibtex
@dataset{zambezi_nlu_2026,
  author    = {Munzwa, Tafadzwa K. et al},
  title     = {Zambezi NLU: Multilingual Maternal & SRH Health Dataset},
  year      = {2026},
  publisher = {Dawa Health},
  license   = {CC-BY-4.0}
}
```

The annotation scheme is based on:

```bibtex
@inproceedings{srikanth-etal-2024-pregnant,
  author    = {Srikanth, Neha and Sarkar, Rupak and Mane, Heran and Aparicio, Elizabeth and Nguyen, Quynh and Rudinger, Rachel and Boyd-Graber, Jordan},
  title     = {Pregnant Questions: The Importance of Pragmatic Awareness in Maternal Health Question Answering},
  booktitle = {Proceedings of the 2024 Conference of the North American Chapter of the Association for Computational Linguistics: Human Language Technologies (Volume 1: Long Papers)},
  year      = {2024},
  address   = {Mexico City, Mexico},
  publisher = {Association for Computational Linguistics},
  pages     = {7253--7268},
  doi       = {10.18653/v1/2024.naacl-long.403},
  url       = {https://aclanthology.org/2024.naacl-long.403/}
}
```

## Funding

Grand Challenges Canada, UNICEF Femtech Ventures, and TogetHER for Health.

© 2026 Dawa Health.
