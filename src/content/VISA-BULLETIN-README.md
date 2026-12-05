# Visa Bulletin priority dates (`src/content/visa-bulletin.json`)

The family sponsorship overview page (VI `/…bao-lanh…` and EN) renders the
"Ngày ưu tiên theo Visa Bulletin" / "Priority dates from the Visa Bulletin"
table from this file only. Nothing else needs to change each month.

Shape:

```json
{
  "month": "YYYY-MM",            // bulletin month, e.g. "2027-01"
  "updated": "YYYY-MM-DD",       // date the file was edited
  "source_url": "https://travel.state.gov/.../visa-bulletin-for-<month>-<year>.html",
  "chargeability": "All Chargeability Areas Except Those Listed",
  "categories": {
    "F1":  {"final_action": "22JAN21", "filing": "01FEB21"},
    "F2A": {"final_action": "22NOV26", "filing": "C"},
    "F2B": {...}, "F3": {...}, "F4": {...}
  }
}
```

Rules for the monthly routine:

* Use the column **All Chargeability Areas Except Those Listed** (this is the
  column that applies to Vietnam-born applicants).
* `final_action` = chart "A. Final Action Dates for Family-Sponsored
  Preference Cases"; `filing` = chart "B. Dates for Filing Family-Sponsored
  Visa Applications".
* Copy values exactly as printed: `DDMONYY` (e.g. `01JAN17`), `C` (current) or
  `U` (unauthorized). The build converts them to 01/01/2017 (VI) and
  Jan 1, 2017 (EN); `C` shows "Hiện hành" / "Current".
* Never guess a value. If the official page cannot be read, leave the file
  unchanged. Cross-check: the USCIS "When to File" page repeats the filing chart.
* Then rebuild and deploy the production site (from `main`, after committing
  the JSON change): `./tools/deploy_com.sh` only. duhoccungcon.us is a
  permanent 301 to https://www.duhoccungcon.com and does not need a content deploy.
