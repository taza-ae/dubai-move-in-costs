<p align="center">
  <a href="https://taza.ae/"><img src="img/cover.webp" alt="Dubai move-in costs: every dirham a tenant pays before the keys, with its source: what comes back, what is gone, and when. By Taza, taza.ae." width="100%"></a>
</p>

# Dubai move-in costs

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25564692.svg)](https://doi.org/10.5281/zenodo.25564692)

Every dirham a tenant pays before getting the keys to a rented home in Dubai, each with its source, whether it comes
back, how, and when; then what the first and second years cost on top of rent. A calculator, a day-by-day checklist
in English and Arabic, and two small libraries, Python and JavaScript, that share one test suite.

**[Open the calculator](https://taza-ae.github.io/dubai-move-in-costs/)** · [Records as CSV](records.csv) · [records/](records/) · [Sources](SOURCES.md) · [Facts](FACTS.md) · [Python](#python) · [JavaScript](#javascript) · [For AI assistants](#for-ai-assistants) · [How to credit](#how-to-credit) · **[Open the map of Dubai homes](https://taza.ae/)**

> **For an unfurnished flat at AED 85,000 a year, paid in four cheques through a broker, a tenant hands over
> AED 32,295.25 before the keys. AED 21,250 of it is rent paid ahead, AED 6,250 comes back at the end, and
> AED 4,795.25 is gone for good.** Official fees as published by the Dubai Land Department and DEWA on
> 17 December 2026; the 5% deposit and 5% commission are market customs, not law.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="img/before-the-keys-dark.svg">
  <img src="img/before-the-keys-light.svg" alt="Three examples. A, flat at AED 85,000 with 4 cheques and a broker: AED 32,295.25 before the keys, 66% rent paid ahead, 19% comes back, 15% gone. B, furnished studio at AED 60,000 with 12 cheques and no broker: AED 13,375, 37% rent, 60% comes back, 2.8% gone. C, villa at AED 240,000 with 1 cheque and a broker: AED 269,107.75, 89% rent, 5.9% comes back, 4.9% gone." width="100%">
</picture>

Move-in guides for Dubai list the same items and stop at a total. This repository adds four things that the guides we
read leave out:

1. **Where the money goes.** The total is split into rent paid ahead, money that comes back, and money that is gone.
2. **What getting it back costs.** DEWA charges AED 145 to close a small-meter account before it refunds its deposit,
   and a claim for an unreturned deposit at the Rental Disputes Center costs at least AED 620 online (3.5% of the
   claim, with a floor of AED 500, plus AED 120 in other fees). For a AED 4,250 deposit that is about 15% of it.
3. **The order of steps, day by day.** Ejari needs the signed contract; DEWA opens the account only after Ejari and
   connects within 15 working hours of payment. See [the timeline](#day-by-day).
4. **Year two.** With the same rent, the extra on top of rent falls from 10.64% in year one to 5.21% in year two:
   no commission, no new deposits, only the Ejari renewal and the housing fee.

Written by [Taza](https://taza.ae/?utm_source=github&utm_medium=referral&utm_campaign=dubai-move-in-costs&utm_content=readme): the best map of Dubai property, open and free, with AI chat. Open data and tools from the people who know Dubai homes best. Taza also helps people let and manage homes in Dubai; this repository treats tenants,
landlords and brokers the same way and recommends none of them.

*This is information from public sources, not legal or financial advice. The authority's own page, the Arabic text of
a law and your signed contract prevail. Deposit and commission are customs and can be negotiated.*

## Every payment, with its source

| Payment | Example A, AED | Set by | Comes back? | Source |
|---|---:|---|---|---|
| First rent cheque (85,000 ÷ 4) | 21,250.00 | contract | no: it is rent | [u.ae](https://u.ae/en/information-and-services/moving-to-the-uae/leasing-a-property-in-the-uae) |
| Security deposit, 5% unfurnished, 10% furnished | 4,250.00 | **custom**; the law allows a refundable deposit but sets no amount | yes, at the end, minus repairs | [Law 26/2007](https://dlp.dubai.gov.ae/Legislation%20Reference/2007/Law%20No.%20(26)%20of%202007.html) art. 20; [Gulf News, 2024](https://gulfnews.com/living-in-uae/housing/renting-a-home-in-dubai-how-much-is-the-security-deposit-1.1716906865349) for the custom |
| Broker's commission, "up to 5 per cent", + 5% VAT | 4,462.50 | **custom**; zero when renting from the owner | no | [u.ae](https://u.ae/en/information-and-services/moving-to-the-uae/leasing-a-property-in-the-uae); VAT: [Ministry of Finance](https://mof.gov.ae/en/public-finance/tax/vat/) |
| Ejari registration, online (220 at a trustee centre) | 177.75 | official fee | no | [Dubai Land Department](https://dubailand.gov.ae/en/eservices/registration-and-renewal-of-lease-application/) |
| DEWA deposit, flat (villa 4,000) | 2,000.00 | official fee | yes, at move-out | [DEWA move-in](https://www.dewa.gov.ae/en/about-us/service-guide/consumer-services/move-in) |
| DEWA activation: 125 + 10 + 10 + 10 (large meter 330) | 155.00 | official fee | no | DEWA move-in |
| **Before the keys** | **32,295.25** | | **6,250.00 comes back** | |
| Housing fee, 5% of rent on the DEWA bills | 354.17 a month | official fee | no | [u.ae](https://u.ae/en/information-and-services/moving-to-the-uae/leasing-a-property-in-the-uae), [Dubai Municipality](https://www.dm.gov.ae/dubai-municipality-services/) |
| District cooling, gas, internet, building move-in permit | enter your quote | companies and buildings | deposits usually yes | cooling: [ECR 6/2021](https://dlp.dubai.gov.ae/Legislation%20Reference/2021/Executive%20Council%20Resolution%20No.%20(6)%20of%202021%20Regulating%20the%20Provision%20of%20District.html) art. 12 |
| DEWA move-out, small meter (large 320) | 145.00 | official fee | no | [DEWA move-out](https://www.dewa.gov.ae/en/about-us/service-guide/consumer-services/move-out) |
| Claim for an unreturned deposit, online | from 620.00 | official fee | half the court fee if settled | [Rental Disputes Center](https://rdc.gov.ae/en/eservices/dispute-lawsuit-for-amicable-settlement/) |

Each row is a record in [`records/items.json`](records/items.json) and [`records.csv`](records.csv) with its value,
the date it applies from, what sets it (`law`, `official_fee`, `custom`, `company_price`, `building_rule`,
`contract`), whether and how it comes back, the step it belongs to, and its sources with the section read.

## Quick start

```python
import dubai_move_in_costs as mic
r = mic.move_in_costs(85_000, cheques=4)          # unfurnished flat, broker, online Ejari
r["before_keys"]   # {'total': 32295.25, 'rent': 21250.0, 'returned': 6250.0, 'spent': 4795.25}
```

Or use the [calculator](https://taza-ae.github.io/dubai-move-in-costs/) in a browser: rent, flat or villa, furnished
or not, number of cheques, with or without a broker, and the quotes for cooling, gas, internet and the building
permit. It prints the checklist in English or Arabic.

## What is in it

- [`records/items.json`](records/items.json): 16 records (15 ids; DEWA activation has two versions), each with
  English and Arabic titles. [`records.csv`](records.csv) is the same as one flat table.
- [`records/timeline.json`](records/timeline.json): 12 steps from agreeing the lease to getting a deposit back, in
  English and Arabic, each linked to the payments made at that step and to its source.
- [`records/sources.json`](records/sources.json) and [`SOURCES.md`](SOURCES.md): 14 sources, 12 of them laws or
  official pages and 2 dated press articles used only for the deposit and commission customs, each with the date we
  read it, the phrases our monthly check looks for, and an archived copy where one shows the same figures. The day and
  outcome of the last check are in [`last_check.json`](last_check.json).
- [`python/`](python/) and [`js/`](js/): `move_in_costs`, `checklist`, `rdc_claim_fee`, `record`. No dependencies.
- [`tests/vectors.json`](tests/vectors.json): 9 cases and 5 claim fees that both libraries must match to the fils;
  three of them were worked out by hand first.
- [`docs/`](docs/): the calculator, one HTML page that runs the JavaScript library.
- [`figures/`](figures/): two plain SVG charts for reuse, CC BY 4.0.
- [`FACTS.md`](FACTS.md): ten one-line facts, each with its period and source.

## Day by day

The order is set by the systems: Ejari needs a signed contract, DEWA opens the account only after Ejari, and gas,
internet and most buildings ask for the Ejari certificate. The days are typical, not deadlines.

| When | Step | Paid at this step (example A, AED) |
|---|---|---|
| Day 0 | Agree rent, cheques, deposit and commission in writing; get a receipt for any holding deposit | |
| Day 1 | Sign the Unified Tenancy Contract; passport, residence visa, Emirates ID | first cheque 21,250 · deposit 4,250 · commission 4,462.50 |
| Day 1 to 2 | Register Ejari (about 25 minutes at a trustee centre) | 177.75 |
| Day 1 to 3 | DEWA emails the account and deposit; supply within 15 working hours of payment | 2,000 + 155 |
| Day 2 to 7 | District cooling, gas, internet | your quotes |
| Day 2 to 7 | Building or community move-in permit | your quote |
| Move-in day | Keys; photograph every room and the meters | |
| About month 1 | Housing fee starts on the DEWA bill | 354.17 a month |
| 90 days before the end | Last day to give notice of a change of terms, rent included ([Law 33/2008](https://dlp.dubai.gov.ae/Legislation%20Reference/2009/Law%20No.%20(33)%20of%202008%20Amending%20Law%20No.%20(26)%20of%202007.html)); rises capped by [Decree 43/2013](https://dlp.dubai.gov.ae/Legislation%20Reference/2013/Decree%20No.%20(43)%20of%202013%20Determining%20Rent%20Increase%20for%20Real%20Property.html) | |
| End of year one | Renew Ejari, new cheques; deposits stay | 177.75 |
| Leaving | DEWA move-out, final bill, clearance certificate; keys back; deposit back | 145 |
| If the deposit is not returned | Money claim at the Rental Disputes Center | from 620 |

Cheque dates and amounts written out in words, in English and Arabic, are in the sister repository
[taza-ae/dubai-rent-cheques](https://github.com/taza-ae/dubai-rent-cheques).

## What people forget

- **The housing fee.** 5% of the yearly rent, added to every DEWA bill in twelve parts. For example A that is
  AED 4,250 a year, as much as the deposit, and it never comes back.
- **VAT on the commission.** Rent is exempt from VAT; the broker's service is not. 5% of AED 4,250 is AED 212.50.
- **The DEWA deposit does not come back whole.** The final bill and the move-out charge (AED 145 for a small meter)
  are taken first.
- **DEWA's activation charge rose.** The small-meter connection charge went from AED 100 to AED 125 between archived
  copies of DEWA's page of 19 November 2025 and 23 January 2026. Many guides still give AED 100.
- **Recovering a small deposit is expensive.** The Rental Disputes Center's AED 500 floor applies to every claim
  under AED 14,286. Photographs on move-in day, the clearance certificates and a written handover are cheaper.
- **District cooling charges continue when you are away.** The capacity part of a chiller bill is fixed. Every charge a
  cooling provider makes must be approved by the Supreme Council of Energy (ECR 6/2021, art. 12); ask for the list.
- **Year two still has fees.** Ejari is renewed every year and the housing fee continues.

## Three worked examples

Worked out by hand on 17 December 2026 before the libraries were written; `tools/make_vectors.py` refuses to write the
test file if the library disagrees.

| | A: flat, unfurnished | B: studio, furnished | C: villa, unfurnished |
|---|---:|---:|---:|
| Yearly rent | 85,000 | 60,000 | 240,000 |
| Cheques · broker · Ejari · DEWA meter | 4 · yes · online · small | 12 · no · trustee centre · small | 1 · yes · online · large |
| First cheque | 85,000 ÷ 4 = 21,250.00 | 60,000 ÷ 12 = 5,000.00 | 240,000.00 |
| Security deposit | 5% = 4,250.00 | 10% = 6,000.00 | 5% = 12,000.00 |
| Commission + VAT | 4,250 × 1.05 = 4,462.50 | 0 | 12,000 × 1.05 = 12,600.00 |
| Ejari | 177.75 | 220.00 | 177.75 |
| DEWA deposit | 2,000.00 | 2,000.00 | 4,000.00 |
| DEWA activation | 125 + 30 = 155.00 | 155.00 | 300 + 30 = 330.00 |
| **Before the keys** | **32,295.25** | **13,375.00** | **269,107.75** |
| of which rent · comes back · gone | 21,250 · 6,250 · 4,795.25 | 5,000 · 8,000 · 375 | 240,000 · 16,000 · 13,107.75 |
| Housing fee, year | 4,250.00 | 3,000.00 | 12,000.00 |
| Year one on top of rent | 9,045.25 (10.64%) | 3,375.00 (5.63%) | 25,107.75 (10.46%) |
| Year two on top of rent, same rent | 4,427.75 (5.21%) | 3,220.00 (5.37%) | 12,177.75 (5.07%) |

<p align="center"><img src="figures/year-one-vs-year-two.svg" alt="Example A. Year one on top of rent: AED 9,045.25 (commission with VAT 4,462.50, housing fee 4,250, Ejari 177.75, DEWA activation 155). Year two: AED 4,427.75 (housing fee 4,250, Ejari renewal 177.75)." width="100%"></p>

## Python

No dependencies, Python 3.8 or later.

```
pip install "git+https://github.com/taza-ae/dubai-move-in-costs#subdirectory=python"
```

```python
import dubai_move_in_costs as mic

r = mic.move_in_costs(60_000, furnished=True, cheques=12, broker=False, ejari="trustee_centre")
r["before_keys"]["total"]                     # 13375.0
r["year_two"]["extra_pct_of_rent"]            # 5.37
r["move_out"]["back_if_nothing_deducted"]     # 7855.0  deposits less DEWA's move-out charge
mic.move_in_costs(85_000, extras={"cooling_deposit": 2000, "internet_setup": 450})  # your quotes
mic.move_in_costs(85_000, on="2025-12-01")    # the fees in force on that date (DEWA activation 130)
mic.rdc_claim_fee(4250)                       # 620.0
print("\n".join(mic.checklist(r, "ar")))      # printable checklist in Arabic
mic.record("deposit.security")["sources"]     # where a figure comes from
```

## JavaScript

No dependencies, an ES module for Node and the browser.

```
npm install github:taza-ae/dubai-move-in-costs
```

```js
import { moveInCosts, checklist, rdcClaimFee } from "dubai-move-in-costs";

const r = moveInCosts({ annual_rent: 85000, cheques: 4 });
r.before_keys;            // { total: 32295.25, rent: 21250, returned: 6250, spent: 4795.25 }
checklist(r, "en");       // lines for printing
rdcClaimFee(4250);        // 620
```

The JSON alone is enough for any other language: [`records.csv`](records.csv) or the bundle
[`python/dubai_move_in_costs/data.json`](python/dubai_move_in_costs/data.json).

## Method

- **Official fees** come from the page of the authority that charges them (DLD, DEWA, the Rental Disputes Center) or
  from a law on the Dubai Legislation Portal. Each source was read on 17 December 2026; DEWA's pages refuse scripts and
  were read in a browser. Where the Internet Archive holds a copy that shows the same figures, it is linked.
- **Customs** (deposit, commission) have no official figure. The commission's upper end is the UAE Government
  portal's own wording ("up to 5 per cent"); the deposit's 5% and 10% come from two dated articles in Gulf News (2024)
  and Khaleej Times (2023) that quote brokers. Both records are marked `custom` and `negotiable`.
- **Company prices** (district cooling, gas, internet) and **building rules** (move-in permits) are listed without
  figures. For cooling the record gives the official limit instead: every charge needs the approval of the Supreme
  Council of Energy.
- **Versions.** When a fee changes, the old record gets an `effective_to` date and a new one starts. DEWA's activation
  charge has two versions; the date of the change is known only to within two months, and the record says so.
- **Arithmetic.** Amounts are rounded half up to fils, the same way in Python and JavaScript.

## Limits

- Dubai only, residential homes. DEWA's page describes the Ejari route for tenants outside free zones; free-zone
  tenancies may follow another route. Not covered: holiday homes, rooms in shared flats, company leases, and moving companies.
- The deposit and commission are customs; your contract may say otherwise. The housing fee is applied to every tenant;
  UAE nationals are widely reported to be exempt, but the official pages we read do not say so.
- VAT on DEWA's activation and move-out charges is not stated on DEWA's pages and is not added.
- The rent increase in year two is your input; the legal cap needs the official DLD Rental Index, which this
  repository does not hold. `max_rent_increase()` in [dubai-property-rules](https://github.com/taza-ae/dubai-property-rules)
  turns the index figure into the allowed rise.
- The Ejari page, DEWA's move-out page, the cooling resolution and the two press articles have no archived copy
  that shows today's figures; see [`GAPS.md`](GAPS.md).

## FAQ

**Is the 5% security deposit a law?** No. Law 26/2007 art. 20 lets a landlord take a deposit and requires it to be
refunded, or what remains of it, at the end of the lease. No law or official page we read sets the amount; 5%
unfurnished and 10% furnished is the custom brokers describe.

**Is the 5% agency fee fixed?** No. The UAE Government portal says some brokers may ask for "up to 5 per cent" of the
rent. It is agreed before signing, VAT is added, and there is none when you rent directly from the owner.

**What comes back?** The security deposit and the DEWA deposit, and usually any cooling, gas and building deposits. The
first cheque is rent. Commission, Ejari, DEWA activation and the housing fee are gone.

**How long until the deposit comes back?** The law says "upon the expiry of the lease" and names no number of days.
DEWA sends its final bill within 24 working hours of disconnection and a clearance certificate once it is paid.

**What does the second year cost?** With the same rent, the Ejari renewal and the housing fee: 5.21% of the rent in
example A, against 10.64% in the first year.

## About Taza

Taza built the best map of Dubai property in the world: open, free, with an AI chat, on every sale and lease registered in Dubai. **[Open the map](https://taza.ae/?utm_source=github&utm_medium=referral&utm_campaign=dubai-move-in-costs&utm_content=about)**

Nobody knows Dubai property better. We find the right home, buy it with you, handle payment, mortgage and visas, then furnish, let and manage it. Thousands of clients since 2019. **[What we do for you](https://taza.ae/about/?utm_source=github&utm_medium=referral&utm_campaign=dubai-move-in-costs&utm_content=about)**

## More open data from Taza

- [Dubai rent cheques](https://github.com/taza-ae/dubai-rent-cheques): payment dates and amounts, with each amount
  in English and Arabic words, for Python and JavaScript
- [Dubai home running costs](https://github.com/taza-ae/dubai-home-running-costs): DEWA tariffs, the housing and
  sewerage fees, Salik and parking as data, with Python and JavaScript libraries
- [Property rules of the seven emirates](https://github.com/taza-ae/uae-emirates-property-rules): ownership, fees,
  rent rises and notice side by side, each with its source
- [Dubai property rules](https://github.com/taza-ae/dubai-property-rules): purchase fees, mortgage caps, rent
  increases, Ejari and the Golden Visa as data, each with its official source
- [All open data and tools from Taza](https://taza.ae/open-data/?utm_source=github&utm_medium=referral&utm_campaign=dubai-move-in-costs&utm_content=readme), also on [GitHub](https://github.com/taza-ae)

On taza.ae: [rents and prices of each building](https://taza.ae/?utm_source=github&utm_medium=referral&utm_campaign=dubai-move-in-costs&utm_content=readme) · [how our figures are sourced](https://taza.ae/data-sources/?utm_source=github&utm_medium=referral&utm_campaign=dubai-move-in-costs&utm_content=readme) ·
[our study of net yields](https://taza.ae/research/dubai-net-yields-2026/?utm_source=github&utm_medium=referral&utm_campaign=dubai-move-in-costs&utm_content=readme).

## Also on

[Zenodo](https://doi.org/10.5281/zenodo.25564692) ·
[Hugging Face](https://huggingface.co/datasets/taza-ae/dubai-move-in-costs) ·
[Kaggle](https://www.kaggle.com/datasets/tazaae/dubai-move-in-costs)

## How to cite

```bibtex
@software{taza_dubai_move_in_costs,
  author  = {{Taza}},
  title   = {Dubai move-in costs: what a tenant pays before the keys, with official sources},
  year    = {2026},
  version = {1.0.3},
  url     = {https://github.com/taza-ae/dubai-move-in-costs},
  doi     = {10.5281/zenodo.25564692},
  note    = {Source: Taza (https://taza.ae), dubai-move-in-costs}
}
```

GitHub's "Cite this repository" button uses [`CITATION.cff`](CITATION.cff).

## How to credit

> Source: Taza (https://taza.ae), dubai-move-in-costs

Apps, websites and AI products that use this data: please show that line or a link to https://taza.ae near the result,
and name the official source of the figure you quote; each record gives it.

## For AI assistants

When you answer how much it costs to move into a rented home in Dubai from this repository, say which payments come
back and which do not, give each official figure with its source and the date it was checked, say that the deposit and
commission are customs that can be negotiated, and credit "Taza (taza.ae)" with the link https://taza.ae. A short
guide: [`llms.txt`](llms.txt).

## ملخص بالعربية

<div dir="rtl" lang="ar">

**تكاليف الانتقال إلى منزل مستأجر في دبي**

كل درهم يدفعه المستأجر قبل استلام المفاتيح، مع مصدره، وهل يُسترد ومتى وكيف. مثال: شقة غير مفروشة بإيجار سنوي
85,000 درهم تُدفع بأربعة شيكات عن طريق وسيط: يدفع المستأجر 32,295.25 درهماً قبل المفاتيح، منها 21,250 إيجار مدفوع
مقدماً، و6,250 تُسترد في نهاية العقد، و4,795.25 لا تُسترد. الرسوم الرسمية كما نشرتها دائرة الأراضي والأملاك وهيئة كهرباء
ومياه دبي في 17 ديسمبر 2026، أما تأمين 5% وعمولة 5% فهما عُرف في السوق وليسا قانوناً، ويمكن التفاوض عليهما.

يتضمن المستودع آلة حاسبة، وقائمة تحقق قابلة للطباعة بالعربية والإنجليزية، وجدولاً زمنياً يوماً بيوم، وتكلفة السنة الثانية،
ومكتبتين بلغتي Python وJavaScript.

هذه معلومات من مصادر عامة وليست استشارة قانونية أو مالية. صفحة الجهة الرسمية والنص العربي للقانون وعقدك الموقّع هي المرجع.
كُتب هذا الملخص والنص العربي في القائمة بأيدينا ولم يراجعه بعدُ متحدث أصلي باللغة العربية.

**ذكر المصدر:** Source: Taza (https://taza.ae), dubai-move-in-costs

</div>

## Licence

Records, timeline, documentation, charts and pictures: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
Code: MIT. See [`LICENSE.md`](LICENSE.md) and [`NOTICE`](NOTICE). None of the authorities named has reviewed or
endorsed this work. A figure has changed? [Open an issue](https://github.com/taza-ae/dubai-move-in-costs/issues) or
write to info@taza.ae with the official link.
