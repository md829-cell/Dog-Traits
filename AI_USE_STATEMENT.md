# AI Use Statement

This project used an AI assistant using the Copilot SDK in VS Code as a development and analysis aid.

## Scope of AI assistance

AI assistance was used to help:

- Create and review the Python script in `isolate_dogs.py`, including filtering the Austin Animal Center outcomes dataset to records where `Animal Type` is `dog`.
- Organize and draft the findings in `DOG_OUTCOME_ANALYSIS.md`, including outcome, age, breed, sex, color, trend, and repeat-outcome summaries.
- Organize and draft the analysis in `DOG_ADOPTION_FACTORS.md`, including the description of a logistic regression analysis and the interpretation of adoption associations.
- Improve the structure and wording of project documentation.
- Identify data-quality issues and limitations that should be reported alongside the findings.

AI tools were not used to collect the source dataset, independently verify every statistic, or make findings on behalf of the project contributors. The Austin Animal Center data remains the source of the reported values.

## Contributor responsibility and review

Human project contributors remain responsible for reviewing the code, reports, and interpretations included in this repository. Before relying on any result, contributors should independently reproduce calculations and verify table values against `Austin_Animal_Center_Dog_Outcomes.csv` or the original Austin Animal Center source data.

AI-generated text or code may contain factual mistakes, stale assumptions, calculation errors, unsupported interpretations, or formatting problems. Particular care is required with:

- Causal language: the analyses are descriptive or associational and do not prove that age, sex, sterilization status, breed, color, names, or other attributes caused an outcome.
- Repeated animal IDs: the same dog may appear in multiple rows, so records are not necessarily independent observations.
- Data quality: missing values, sparse categories, inconsistent breed labels, and incomplete 2025 data can affect results.
- Model interpretation: odds ratios describe the fitted model and should not be treated as individual-level predictions or guarantees.

## Data and privacy

The AI-assisted work focused on the project datasets and project documentation. Personal information that may be present in the source records should not be added to prompts, reports, or discussion materials unnecessarily. Contributors should follow applicable data-use, privacy, licensing, attribution, and repository policies.

## Transparency

This statement records AI use at the project level and does not claim that every sentence or line of code was produced by AI. It should be updated if substantive AI-assisted contributions are added to future work.
