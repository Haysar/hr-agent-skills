# Predefined system placeholders

Source: Personio Help Center, "Create Document Templates - Placeholders". Always English, lowercase, underscores, inside `{{ }}`.

| Placeholder | Employee attribute | Typical wording it replaces |
|---|---|---|
| `first_name` | First name (legal) | Vorname |
| `last_name` | Last name | Nachname |
| `preferred_name` | Name (preferred) | Rufname |
| `email` | Email address | E-Mail |
| `position` | Position | Funktion, Stelle, Jobtitel |
| `department` | Department | Abteilung |
| `team_id` | Team | Team |
| `gender` | Gender | (prefer a gender variable for wording) |
| `status` | Status | Status (active, onboarding, ...) |
| `employment_type` | Employment type | Anstellungsart (internal, external) |
| `hire_date` | Hire date | Eintrittsdatum, Anstellung seit |
| `probation_period` | Duration of probation | Probezeit (Dauer) |
| `probation_period_custom` | Probation period end | Ende der Probezeit |
| `contract_end_date` | Contract end date | Befristet bis |
| `termination_type` | Termination type | Art der Kündigung |
| `termination_reason` | Termination reason | Kündigungsgrund |
| `termination_date` | Termination date | Austrittsdatum, Kündigungsdatum |
| `last_working_day` | Last working day | Letzter Arbeitstag |
| `document_date` | Document's creation date | Datum des Dokuments, Ort und Datum |
| `full_time_weekly_working_hours` | Weekly hours | Wochenarbeitszeit (Vollzeit) |
| `children` | Children | Kinder |
| `supervisor` | Supervisor's full name | Vorgesetzte/r |
| `supervisor_position` | Supervisor's position | Funktion der Vorgesetzten |
| `office_id` | Workplace | Arbeitsort |
| `subcompany` | Legal entity | Gesellschaft |
| `fix_salary` | Effective salary | Fixlohn (sensitive: never put real values in templates) |
| `hourly_salary` | Hourly wages | Stundenlohn |
| `fte` | Full-Time Equivalent | Pensum, Beschäftigungsgrad |
| `last_login` | Last login | Letzter Login |
| `cost_centers` | Cost center | Kostenstelle |
| `date_of_birth` | Date of birth | Geburtsdatum |

Date attributes (accept a `|format`): hire_date, probation_period_custom, contract_end_date, termination_date, last_working_day, document_date, date_of_birth, last_login.

Mapping hints
- Address of the employee (street, postcode, city) has no predefined placeholder. It needs custom attributes that exist in the account, or free placeholders. Ask the user which custom attributes exist in their account (exact names), see `patterns.md`.
- "Ort, Datum" in a letter: `[CITY], {{document_date|j. F Y}}`. The place is fixed text.
- Employee name in running text: `{{first_name}} {{last_name}}`; in formal references the pattern `||Herr|Frau|| {{last_name}}` is used.
- Avoid `fix_salary` and other pay data in anything that may be forwarded; the template itself must never contain real amounts.
