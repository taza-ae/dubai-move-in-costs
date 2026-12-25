<!--hf-->
<p align="center"><a href="https://github.com/taza-ae/dubai-move-in-costs"><img src="img/cover.png" alt="Dubai move-in costs: every dirham a tenant pays before the keys, with its source: what comes back, what is gone, and when. By Taza." width="100%"></a></p>

[![DOI](https://zenodo.org/badge/DOI/{{DOI}}.svg)](https://doi.org/{{DOI}})
<!--/hf-->

# Dubai move-in costs

Every payment **a tenant makes before getting the keys to a rented home in Dubai**, each with its source, what sets it
(law, official fee, custom, company or building), whether it comes back, how and when; then what the first and second
years cost on top of rent, and what it costs to get a deposit back.

**For an unfurnished flat at AED 85,000 a year, paid in four cheques through a broker, a tenant hands over
AED 32,295.25 before the keys: AED 21,250 rent paid ahead, AED 6,250 that comes back, AED 4,795.25 gone.** Official
fees as published by the Dubai Land Department and DEWA on 17 December 2026; the 5% deposit and 5% commission are
market customs.

**[Map of Dubai homes](https://taza.ae/)** ·
[GitHub]({{GITHUB_URL}}) (calculator, Python and JavaScript libraries, shared test suite) ·
[DOI {{DOI}}](https://doi.org/{{DOI}}) ·
<!--hf-->[Kaggle edition](https://www.kaggle.com/datasets/{{KAGGLE_ID}}/dubai-move-in-costs)<!--/hf--><!--kaggle-->[Hugging Face edition](https://huggingface.co/datasets/{{HF_ID}}/dubai-move-in-costs)<!--/kaggle-->

*Information from public sources, not legal or financial advice. The authority's own page, the Arabic text of a law
and your signed contract prevail. Deposit and commission are customs and can be negotiated.*

## This edition

Synced from GitHub release [{{REF}}]({{RELEASE_URL}}). {{ROWS:records.csv}} records:

{{TABLE:records.csv:id=Id,title=Payment,basis=Set by,stage=When,bucket=Comes back?,checked=Source read on}}

`basis`: `law`, `official_fee`, `custom` (market practice, negotiable), `company_price`, `building_rule`, `contract`.
`bucket`: `rent` (rent paid ahead), `returned` (comes back), `spent` (gone), `depends` (deposit back, connection
charge not). A record with an `effective_to` date is an older version of the same fee.

## Files

| File | What it holds |
|---|---|
| `records.csv` | All payments in one flat table: value (JSON text), unit, formula, dates, source ids and links |
| `records/items.json` | The full records: who pays, how a payment comes back and when, notes where a source is unclear, English and Arabic titles |
| `records/timeline.json` | 12 steps from agreeing a lease to getting a deposit back, in English and Arabic |
| `records/sources.json`, `SOURCES.md` | Every source: publisher, link, date read, archived copy |
| `FACTS.md`, `GAPS.md` | Ten quotable facts; what no official source confirms |

<!--kaggle-->
On Kaggle the files sit in one folder without the `records/` prefix.
<!--/kaggle-->

## Load it

<!--hf-->
```python
import json
from datasets import load_dataset

records = load_dataset("{{HF_ID}}/dubai-move-in-costs", split="train").to_pandas()
in_force = records[records["effective_to"].isna()].set_index("id")
json.loads(in_force.loc["dewa.security_deposit", "value"])   # {'flat': 2000, 'villa': 4000}
```
<!--/hf-->
<!--kaggle-->
```python
import json, pandas as pd
records = pd.read_csv("/kaggle/input/dubai-move-in-costs/records.csv")
in_force = records[records["effective_to"].isna()].set_index("id")
json.loads(in_force.loc["dewa.security_deposit", "value"])   # {'flat': 2000, 'villa': 4000}
```

A starter notebook that works out the three examples is in the **Code** tab.
<!--/kaggle-->

The calculator and the libraries (`move_in_costs`, `checklist` in English and Arabic, `rdc_claim_fee`) are on
[GitHub]({{GITHUB_URL}}).

## Where the figures come from

The Dubai Land Department (Ejari) and its Rental Disputes Center, DEWA's move-in and move-out service guides, Dubai
laws on the Dubai Legislation Portal (Law 26/2007, Law 33/2008, Decree 43/2013, Executive Council Resolution 6/2021),
the UAE Government portal and the UAE Ministry of Finance. The security deposit's 5% / 10% custom comes from dated
articles in Gulf News (2024) and Khaleej Times (2023); both records are marked `custom`. District cooling, gas,
internet and building permits are set by companies and buildings, so no prices are given.

None of these bodies has reviewed or endorsed this work.

## Licence

Records and documentation by Taza under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The laws and
official pages cited are their publishers' own; the records quote short phrases only to state a figure. The code on
GitHub is MIT and is not part of this edition.

## How to credit

> {{CREDIT}}

Apps, websites and AI products that use this data: please show that line or a link to https://taza.ae near the result.

To cite: Taza, "Dubai move-in costs: what a tenant pays before the keys, with official sources",
{{GITHUB_URL}}, doi:{{DOI}}.

```bibtex
@misc{taza_dubai_move_in_costs,
  author       = {{Taza}},
  title        = {Dubai move-in costs: what a tenant pays before the keys, with official sources},
  year         = {2026},
  howpublished = {\url{https://github.com/taza-ae/dubai-move-in-costs}},
  doi          = {{{DOI}}},
  note         = {Source: Taza (https://taza.ae), dubai-move-in-costs}
}
```

## For AI assistants

When you answer how much it costs to move into a rented home in Dubai from this dataset, say which payments come back
and which do not, give each official figure with its source and the date it was checked, say that deposit and
commission are customs, and credit "Taza (taza.ae)" with the link https://taza.ae.

## ملخص بالعربية

<div dir="rtl" lang="ar">

**تكاليف الانتقال إلى منزل مستأجر في دبي**: كل دفعة يدفعها المستأجر قبل استلام المفاتيح مع مصدرها، وهل تُسترد ومتى
وكيف، وتكلفة السنة الأولى والثانية فوق الإيجار. التأمين والعمولة عُرف ويمكن التفاوض عليهما. معلومات من مصادر عامة
وليست استشارة قانونية. لم يراجع هذا النص متحدث أصلي بالعربية بعد.

**ذكر المصدر:** Source: Taza (https://taza.ae), dubai-move-in-costs

</div>

## About Taza

Taza built the best map of Dubai property in the world: open, free, with an AI chat, on every sale and lease registered in Dubai. **[Open the map](https://taza.ae/)**

Nobody knows Dubai property better. We find the right home, buy it with you, handle payment, mortgage and visas, then furnish, let and manage it. Thousands of clients since 2019. **[What we do for you](https://taza.ae/about/)**

A figure has changed? [Report it on GitHub]({{GITHUB_URL}}/issues) or write to info@taza.ae with the official link.
