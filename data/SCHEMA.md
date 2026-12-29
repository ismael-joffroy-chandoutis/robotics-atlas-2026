# Data format

Every file exists in JSON and CSV. Fields ending in `_en` and `_fr` hold the same content in two languages. Quotes stay in the original language. Dates are ISO dates, shortened when the source gives only a month or a year.

| File | One row is | Main fields |
|---|---|---|
| `facts` | one fact | `id`, `family`, `topic`, `entity`, `country`, `claim_en`, `claim_fr`, `value`, `unit`, `period`, `status`, `source_*`, `accessed`, `quote`, `check`, `key` |
| `robots` | one machine | `name`, `name_fr`, `maker`, `country`, `family`, `stage`, `announced`, `price`, `deliveries`, `note_*`, `source_url`, `quote` |
| `demos` | one film or event | `title`, `maker`, `date`, `video_url`, `control`, `speed`, `editing`, `note_*`, `source_url`, `quote` |
| `track_record` | one past prediction | `who`, `kind`, `made_on`, `deadline`, `prediction_*`, `quote`, `outcome`, `outcome_*`, `outcome_source_url` |
| `horizons` | one statement about the future | `year`, `level`, `family`, `confidence`, `statement_*`, `signals_*`, `basis` (ids of facts) |
| `humanoid_forecasts` | one published sales forecast | `year`, `low`, `high`, `label_*`, `note_*`, `source_url` |
| `families` (JSON only) | one field of robotics | `id`, `name_*`, `summary_*`, `note_*` |

## Values

- `status`: `verified` (primary or independent source), `company_claim` (stated by the company or party concerned), `estimate`, `forecast`.
- `check`: `confirmed` (the source was opened again and supports the line) or `corrected` (the line was changed after this second reading).
- `key`: true for the facts shown in the "End of 2026" tab.
- `stage`: `production`, `limited_deployment`, `pilot`, `prototype`, `announced`, `discontinued`.
- `control`: `autonomous_independently_observed`, `autonomous_claimed`, `mixed`, `teleoperated`, `preprogrammed`, `undisclosed`.
- `level`: `likely` (at least 70%), `possible` (25% to 70%), `unlikely` (less than 25%). `confidence`: `high`, `medium`, `low`.
- `outcome`: `met`, `partly`, `missed`, `too_early`.
