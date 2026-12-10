# Austin Animal Center Dog Outcomes Analysis

## Dataset Summary

- Source: `Austin_Animal_Center_Dog_Outcomes.csv`
- 94,505 outcome records
- 12 columns
- 80,123 unique animal IDs
- 14,382 repeated animal IDs
- Outcome dates range from October 2013 through May 2025
- 84.3% of records include a name

## Outcome Distribution

| Outcome | Count | Percentage |
|---|---:|---:|
| Adoption | 47,475 | 50.24% |
| Return to Owner | 22,688 | 24.01% |
| Transfer | 20,566 | 21.76% |
| Euthanasia | 2,215 | 2.34% |
| Rto-Adopt | 989 | 1.05% |
| Died | 403 | 0.43% |
| Disposal | 96 | 0.10% |
| Missing | 35 | 0.04% |
| Stolen | 5 | 0.01% |
| Relocate | 2 | <0.01% |
| Lost | 1 | <0.01% |
| Unknown/missing value | 30 | 0.03% |

## Outcome Subtypes

| Subtype | Count | Percentage |
|---|---:|---:|
| Missing/blank | 63,159 | 66.83% |
| Partner | 19,626 | 20.77% |
| Foster | 7,543 | 7.98% |
| Suffering | 1,032 | 1.09% |
| Out State | 916 | 0.97% |
| Aggressive | 608 | 0.64% |
| Offsite | 363 | 0.38% |
| In Kennel | 236 | 0.25% |
| Field | 221 | 0.23% |
| Behavior | 175 | 0.19% |
| At Vet | 131 | 0.14% |
| Rabies Risk | 110 | 0.12% |
| Court/Investigation | 103 | 0.11% |
| Medical | 87 | 0.09% |
| In Foster | 77 | 0.08% |

## Sex at Outcome

| Sex | Count | Percentage |
|---|---:|---:|
| Neutered Male | 38,744 | 41.00% |
| Spayed Female | 33,350 | 35.29% |
| Intact Male | 11,442 | 12.11% |
| Intact Female | 10,228 | 10.82% |
| Unknown | 740 | 0.78% |
| Missing | 1 | <0.01% |

## Outcome Rates by Sex

| Sex | Adoption | Return to Owner | Transfer | Euthanasia |
|---|---:|---:|---:|---:|
| Neutered Male | 61.3% | 22.0% | 13.6% | 1.5% |
| Spayed Female | 67.0% | 18.7% | 12.1% | 1.0% |
| Intact Male | 5.7% | 41.1% | 44.9% | 6.1% |
| Intact Female | 6.9% | 30.4% | 55.4% | 5.2% |
| Unknown | 3.3% | 14.7% | 64.7% | 8.4% |

The sterilized animal categories have substantially higher adoption rates than intact animal categories.

## Age Distribution

| Age Band | Count | Percentage |
|---|---:|---:|
| Under 1 month | 2,093 | 2.21% |
| 1-5 months | 19,268 | 20.39% |
| 6-11 months | 26,478 | 28.02% |
| 1-2 years | 25,208 | 26.67% |
| 3-6 years | 13,439 | 14.22% |
| 7-14 years | 7,761 | 8.21% |
| 15+ years | 249 | 0.26% |

Nine age values could not be parsed.

## Outcome Rates by Age Band

| Age Band | Adoption | Return to Owner | Transfer | Euthanasia |
|---|---:|---:|---:|---:|
| Under 1 month | 0.9% | 8.1% | 83.2% | 2.2% |
| 1-5 months | 69.4% | 5.5% | 23.2% | 0.9% |
| 6-11 months | 57.6% | 20.0% | 19.8% | 1.3% |
| 1-2 years | 46.2% | 29.0% | 20.2% | 2.8% |
| 3-6 years | 36.8% | 38.5% | 19.5% | 3.3% |
| 7-14 years | 28.9% | 45.2% | 17.9% | 5.9% |
| 15+ years | 12.0% | 65.9% | 5.6% | 15.7% |

Puppies aged 1-5 months have the highest adoption rate. Adoption decreases and euthanasia increases as age increases. Dogs under 1 month have a high transfer rate, while dogs aged 15+ have a high return-to-owner rate.

## Most Common Breeds

| Breed | Count | Percentage |
|---|---:|---:|
| Pit Bull Mix | 10,151 | 10.74% |
| Labrador Retriever Mix | 8,812 | 9.32% |
| Chihuahua Shorthair Mix | 6,920 | 7.32% |
| German Shepherd Mix | 4,053 | 4.29% |
| Pit Bull | 3,407 | 3.61% |
| Labrador Retriever | 2,029 | 2.15% |
| Chihuahua Shorthair | 2,009 | 2.13% |
| Australian Cattle Dog Mix | 1,991 | 2.11% |
| German Shepherd | 1,826 | 1.93% |
| Dachshund Mix | 1,191 | 1.26% |
| Boxer Mix | 1,185 | 1.25% |
| Border Collie Mix | 1,150 | 1.22% |
| Siberian Husky Mix | 978 | 1.03% |
| Miniature Poodle Mix | 928 | 0.98% |
| Australian Shepherd Mix | 877 | 0.93% |

## Top Breed Adoption Rates

Only breeds with at least 100 records are included.

| Breed | Records | Adoption | Return to Owner | Transfer |
|---|---:|---:|---:|---:|
| Blue Lacy Mix | 232 | 72.4% | 14.2% | 9.9% |
| Plott Hound | 101 | 70.3% | 11.9% | 12.9% |
| Black/Tan Hound Mix | 158 | 69.0% | 16.5% | 13.9% |
| Redbone Hound Mix | 115 | 68.7% | 20.0% | 7.8% |
| Black Mouth Cur Mix | 534 | 68.5% | 11.8% | 16.9% |
| Siberian Husky/German Shepherd | 130 | 68.5% | 16.2% | 15.4% |
| Black Mouth Cur | 122 | 68.0% | 9.8% | 20.5% |
| Catahoula | 145 | 66.9% | 17.2% | 12.4% |
| German Shepherd/Siberian Husky | 110 | 64.5% | 20.9% | 12.7% |
| Labrador Retriever/Great Pyrenees | 167 | 64.1% | 12.6% | 21.0% |

## Most Common Colors

| Color | Count | Percentage |
|---|---:|---:|
| Black/White | 11,213 | 11.86% |
| Brown/White | 5,385 | 5.70% |
| White | 5,190 | 5.49% |
| Black | 4,948 | 5.24% |
| Tan/White | 4,938 | 5.23% |
| Tan | 4,092 | 4.33% |
| Brown | 3,848 | 4.07% |
| Black/Tan | 3,626 | 3.84% |
| Tricolor | 3,459 | 3.66% |
| Black/Brown | 3,424 | 3.62% |
| White/Black | 3,409 | 3.61% |
| White/Brown | 3,090 | 3.27% |
| Blue/White | 2,942 | 3.11% |
| Brown Brindle/White | 2,848 | 3.01% |
| Brown/Black | 2,799 | 2.96% |

## Adoption Trend

| Year | Outcomes | Adoption Rate |
|---:|---:|---:|
| 2013 | 2,660 | 41.1% |
| 2014 | 10,621 | 42.8% |
| 2015 | 10,267 | 43.6% |
| 2016 | 9,945 | 48.7% |
| 2017 | 9,943 | 47.2% |
| 2018 | 9,749 | 48.9% |
| 2019 | 11,095 | 50.7% |
| 2020 | 5,524 | 50.7% |
| 2021 | 6,156 | 57.6% |
| 2022 | 6,411 | 53.2% |
| 2023 | 5,066 | 60.7% |
| 2024 | 5,226 | 66.2% |
| 2025 | 1,812 | 62.7% |

The adoption rate rose from 41.1% in 2013 to 66.2% in 2024. The 2025 result is incomplete because the dataset only includes outcomes through May 2025.

## Repeat Outcomes

- 8,174 animal IDs occur twice.
- 1,740 animal IDs occur three times.
- 485 animal IDs occur four times.
- 141 animal IDs occur five times.
- The maximum number of outcomes for one animal ID is 33.
- 10,655 animal IDs have two or more outcomes.
- 26.5% of rows belong to animals with repeated IDs.

The most common repeated-ID patterns include adoption followed by adoption and transfer, return to owner followed by return to owner, and return to owner followed by adoption.

## Data Quality and Limitations

- 63,159 rows have blank outcome subtypes.
- 30 rows have missing outcome types.
- One row has a missing sex value.
- 20 rows have a birth date after the outcome date.
- 83 rows have a non-positive calculated age.
- Five rows have calculated ages over 20 years.
- No calculated age is over 25 years.
- Date of birth and outcome date parsing was successful for every row.
- Repeated animal IDs are legitimate only for some records; a repeated ID can represent a dog returning to the center or multiple lifecycle outcomes.
- Adoption rates are descriptive associations and do not establish causation.
- 2020 and later outcomes should be interpreted considering possible pandemic-era data and changing intake or reporting volumes.
- The 2025 annual aggregate is incomplete because the source ends in May.
