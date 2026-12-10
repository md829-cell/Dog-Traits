# Factors Associated with Dog Adoption

## Objective

This report examines characteristics associated with a dog outcome of **Adoption** in the Austin Animal Center dog outcomes dataset.

Source: `Austin_Animal_Center_Dog_Outcomes.csv`

The analysis is descriptive. It identifies associations in shelter records, not causal effects or individual predictions.

## Study Population

- 94,475 records with a recorded outcome type
- 47,475 adoption outcomes
- Overall adoption rate: **50.25%**
- Records with missing outcome type were excluded

Adoption was compared with every other recorded outcome, including transfer, return to owner, euthanasia, and other outcomes.

## Statistical Method

A logistic regression model estimated adoption odds while simultaneously accounting for:

- Age band
- Sex and sterilization status
- Breed group
- Color group
- Whether the dog had a name
- Outcome year

Rare breeds and colors were grouped into "Other" categories. The most common breed and color categories were retained separately. The model was split into training and test sets.

- Test-set area under the ROC curve: **0.844**
- This indicates good separation between adopted and non-adopted records in the test data

Odds ratios below compare categories in the adjusted model. They should be interpreted as associations with adoption rather than proof that an attribute caused adoption.

## Strongest Factors

### 1. Sterilization Status

Sterilization status was the strongest adjusted factor.

| Sex at outcome | Adoption rate | Adjusted odds ratio |
|---|---:|---:|
| Spayed Female | 67.0% | 51.49 |
| Neutered Male | 61.3% | 42.09 |
| Intact Male | 5.7% | 0.88 |
| Intact Female | 6.9% | Baseline |
| Unknown | 3.3% | 0.70 |

Spayed females and neutered males had much higher adoption rates than intact dogs.

The adjusted model does not establish that sterilization itself causes adoption. At shelters, sterilization may be completed before adoption or be strongly associated with dogs placed into the adoption process.

### 2. Age

Age had a large adjusted relationship with adoption.

| Age band | Records | Adoption rate | Adjusted odds ratio |
|---|---:|---:|---:|
| 1-5 months | 19,265 | 69.4% | 5.21 |
| 6-11 months | 26,465 | 57.6% | 1.79 |
| 1-2 years | 25,200 | 46.2% | Baseline |
| 3-6 years | 13,434 | 36.8% | 0.55 |
| 7-14 years | 7,760 | 28.9% | 0.38 |
| 15+ years | 249 | 12.0% | 0.12 |
| Under 1 month | 2,093 | 0.9% | 0.21 |

Young dogs aged 1-5 months had the strongest positive age association. Their adjusted adoption odds were approximately five times those of dogs aged 1-2 years.

Senior dogs aged 15+ had very low adoption rates and only 12% of their adoption odds compared with the 1-2-year baseline.

The under-1-month category had an exceptionally low 0.9% adoption rate because many newborn dogs had transfer outcomes instead.

## 3. Breed

Breed showed more modest effects than age or sterilization status.

### Highest observed adoption rates

Only breeds with at least 100 records are shown.

| Breed | Records | Adoption rate |
|---|---:|---:|
| Blue Lacy Mix | 231 | 72.7% |
| Plott Hound | 101 | 70.3% |
| Black/Tan Hound Mix | 158 | 69.0% |
| Redbone Hound Mix | 115 | 68.7% |
| Black Mouth Cur Mix | 534 | 68.5% |
| Siberian Husky/German Shepherd | 130 | 68.5% |
| Black Mouth Cur | 122 | 68.0% |
| Catahoula | 145 | 66.9% |
| German Shepherd/Siberian Husky | 110 | 64.5% |
| Labrador Retriever/Great Pyrenees | 167 | 64.1% |

### Lowest observed adoption rates

Only breeds with at least 100 records are shown.

| Breed | Records | Adoption rate |
|---|---:|---:|
| Pug | 175 | 6.3% |
| Shih Tzu Mix | 437 | 11.0% |
| Shih Tzu | 309 | 11.0% |
| Lhasa Apso Mix | 160 | 11.2% |
| Yorkshire Terrier | 253 | 21.7% |
| Pug Mix | 178 | 21.9% |
| Pekingese Mix | 100 | 23.0% |
| Pomeranian Mix | 166 | 24.7% |
| Cocker Spaniel Mix | 161 | 25.5% |
| Beagle | 177 | 28.2% |

The adjusted model found smaller breed associations after age and sex were controlled. The largest positive breed associations included:

- Anatol Shepherd Mix: 1.23 adjusted odds ratio
- German Shepherd: 1.21
- Cairn Terrier Mix: 1.20
- Staffordshire Mix: 1.17
- Australian Cattle Dog Mix: 1.10

Several common breeds had negative adjusted associations:

- Miniature Schnauzer Mix: 0.66 odds ratio
- Pit Bull Mix: 0.72
- Labrador Retriever: 0.73
- Rat Terrier Mix: 0.76
- Pit Bull: 0.79
- Miniature Poodle Mix: 0.81

Breed labels are broad, inconsistent, and often mix breed names and designations. Breed therefore should not be interpreted as a precise measure of genetics or temperament.

## 4. Coat Color

Color had weaker associations than age and sex.

In the adjusted model, the strongest positive color associations were:

| Color | Adjusted odds ratio |
|---|---:|
| Blue/White | 1.33 |
| Black/Brown | 1.28 |
| Black/Tan | 1.26 |
| Tricolor | 1.23 |
| Black/White | 1.15 |

Several raw color categories had high adoption rates:

- Blue Tick: 69.6%
- Black/Brown Brindle: 61.9%
- Black/Tricolor: 61.0%
- Red Tick: 60.0%
- Brown Merle: 58.7%

Color appears to be a modest predictor, but the category system is highly detailed and may act as a proxy for breed or appearance. It should not be treated as a causal adoption driver.

## 5. Name

Named dogs had a raw adoption rate of **51.2%**, compared with **45.0%** for unnamed dogs.

In the adjusted model, having a name had essentially no residual effect:

- Named dogs: 0.995 adjusted odds ratio relative to unnamed dogs

The apparent name difference in the raw data is likely largely explained by other factors such as age, breed, and shelter processing.

## 6. Outcome Year

The model found an upward year association, consistent with the increase in adoption share seen in the historical trend.

Because year was standardized in the model, the reported odds ratio was:

- 1.542 per standard-deviation increase in year

This corresponds to the observed long-term shift toward adoption after 2013. The 2025 portion is incomplete because the dataset ends in May.

## Factor Ranking

Based on the adjusted model and raw adoption rates:

1. **Sex and sterilization status:** strongest factor
2. **Age:** strongest next factor
3. **Breed:** moderate and inconsistent
4. **Color:** modest
5. **Name:** weak after adjustment
6. **Outcome year:** reflects overall changes in shelter outcomes over time

## Practical Interpretation

The dataset suggests that dogs most likely to appear with an adoption outcome tend to be:

- Spayed or neutered
- Between 1 and 11 months old
- Recorded in certain breed categories
- Part of more recent outcome years

Dogs least likely to appear with an adoption outcome tend to be:

- Intact
- Under 1 month or 15+ years old
- Senior or older dogs
- Recorded in several low-adoption breed categories

These findings describe shelter record patterns. They do not account for every real-world factor, such as individual temperament, health, length of stay, marketing, foster placement, adopter preferences, or shelter capacity.

## Limitations

- Repeated animal IDs may represent return visits or multiple outcomes and can make records statistically dependent.
- Sex at outcome also reflects sterilization status, which may follow a placement decision.
- Breed is owner or intake staff classification, not a laboratory-confirmed breed.
- The color and breed fields contain many sparse categories.
- Adoption is compared with all non-adoption outcomes rather than only against transfers or only against return-to-owner outcomes.
- The model does not include health, behavior, length of stay, or foster status.
- Odds ratios and raw rates are associations, not causal estimates.
