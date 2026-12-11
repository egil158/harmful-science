# Harmful Science — curated edition

The current edition contains 71 entries across 10 fields. The seven standalone Epidemiology cases have been removed at the editor’s request to prioritize major documented harm and clinical impact. The genetics-curated edition contained 55 entries across 10 fields. Genetics is curated for clinical, legal and major research-program impact. Three nonpsychiatric cases are added, four less directly consequential research cases are removed, and Duke chemotherapy selection moves from Cancer to Genetics without duplication. The Top 6 and other entries are retained. Historical claims displayed here are not endorsements or medical advice.

## Inclusion criteria

- Major documented injury, discriminatory policy, substantial clinical use or decision risk, or a major aggregate evidence failure.
- A traceable role for statistical analysis in the original claim, validation, evidence synthesis or clinical evaluation. A later statistical study alone does not establish that statistics caused the original harm.
- One entry per historical event; related subclaims merged when appropriate.

Every retained CSV row includes `statistical_participation`, `statistical_evidence` and `evidence_scope`. These record the specific operation or role and a supporting source. Statistical participation is not synonymous with a statistical method being the sole cause. Some entries concern descriptive statistics, surrogate endpoint choice, fabricated trial data or reporting bias rather than inferential mathematics. Aggregate records do not imply individual injury. This review used the existing archive and targeted public-source checks, primarily abstracts, historical reviews and investigations; it is not a full-text systematic review of every underlying study. The MMR entry covers the 2003–2004 statistical studies reviewed by the Institute of Medicine, excluding Wakefield’s 1998 case series. The contribution of these studies to the broader vaccine scare has not been separately quantified. Fisher's case is retained for a documented public-health argument, not attributable deaths. 

## Psychiatry expansion

New entries were checked against original studies or published investigations, and follow-up reviews or clinical guidelines. Descriptive rates, repeated-measures ANOVA, diagnostic thresholds, regression, meta-analysis and selective trial reporting are distinguished. Clinical decision risk is not equivalent to documented patient injury. Conversion therapy is included as a historical harmful practice, not as a classification of sexual orientation as a disorder. Niacin for schizophrenia was deferred pending stronger documentation of clinical harm or impact; serotonin theory and general psychiatric neuroimaging claims were deferred pending more specific evidence of original statistical support and clinical harm. The historical depression candidate-gene failure was already included. Existing 37 rows were not re-audited.

## Category refinement

This edition reorganizes the existing 45 records into 10 fields without adding or deleting any case or changing its claim, year, sources or evidence assessment. Cardiovascular & Metabolic Medicine contains seven records formerly in Medicine & Public Health. Blood Testing & Diagnostics contains Theranos, ovarian cancer screening (blood CA-125 plus ultrasound), and the blood cortisol test for melancholic depression. These are classified by diagnostic modality rather than disease specialty; each record remains in exactly one field. The remaining four Medicine & Public Health records cover other clinical and public-health failures.

## Publish

The public page preserves the original minimal claim-only layout, category filters, search, one representative hyperlink per claim and chronological order. Edit `cases.csv` and `categories.csv` and run `python3 build.py` to rebuild. Upload the files (including `.nojekyll`) to the GitHub Pages repository root. Do not publish the separate review log unless desired.

## Nutrition and homepage update

Five cases added: fish advice in stable angina (DART/DART-2), annual high-dose vitamin D, vitamin E and coronary disease, selenium cancer prevention, and homocysteine-lowering B vitamins. Positive original statistical evidence and later adverse outcomes are recorded separately. The fish and vitamin D cases involve extrapolation across populations or regimens, not exact replications. Vitamin E and selenium cases describe particular interventions, not blanket conclusions about dietary nutrients. Existing cases were not re-audited.

The homepage opens in the Top filter, an editorial selection of 6 historically important cases (not a numerical severity ranking). Top is a view, not a category; the same single record is reused and remains in exactly one field. All and the field filters remain available; every view preserves chronological ordering and a single representative link. Change the `featured` field in cases.csv (1 or 0) to edit the Top selection, then rebuild.

## Genetics update

Seven additions cover bipolar chromosome 11 linkage, schizophrenia chromosome 5 linkage, DRD2/ANKK1 and alcohol use disorder, historical schizophrenia candidate genes, an autism SNP classifier, antidepressant pharmacogenetic response, and MAOA forensic extrapolation. The existing depression candidate-gene record was moved and rewritten around the original 5-HTTLPR claim and the 2019 reassessment. Major replication and validation failures are included as a distinct evidence type, not as established individual patient harm. Lobotomy was removed at the editor’s request; this is not a re-audit of other descriptive-statistics cases. Its Top slot is replaced with dialysis for schizophrenia, whose positive 1983 paper used repeated-measures ANOVA. Original and follow-up source links and limitations are in the CSV; the public page retains one representative link per entry. The earlier counts in historical update sections describe those versions.

## Genetics curation

Removed the early bipolar chromosome 11 and schizophrenia chromosome 5 linkage claims, the DRD2/ANKK1 alcoholism association, and the autism SNP classifier: these are research or proposed diagnostic failures without documented clinical adoption or individual injury in the archive. Retained the broad schizophrenia and depression candidate-gene failures as research-program cases, not documented patient injury. Added MTHFR thrombophilia testing, two specific cardiomyopathy variant misclassifications, and the early genotype-guided warfarin dosing failure in COAG. The latter is a model- and subgroup-specific outcome, not a failure of all pharmacogenetics; EU-PACT and updated CPIC guidance are cited. Moved Duke to Genetics with its original Top status unchanged. All other records remain unchanged and were not re-audited.

## Plain-English titles

All 55 public-facing titles were reviewed and rewritten where useful for a general audience. Technical claim, method, evidence, limitations, category, year, source links and Top selection are unchanged. Specific drug, gene and disease names remain where needed to preserve scope. The original evidence was not re-audited.

## Direct claim titles

Public titles present historical claims in direct language, not as endorsements or current medical facts. Removed unnecessary modal and distancing wording in titles. Original claim text, evidentiary limitations, study populations, sources and all other CSV fields remain unchanged. Titles are paraphrased claims, not verbatim quotations. No evidence re-audit was performed.

## Surgery and nephrology expansion

Added five records: knee lavage, vertebroplasty, renal artery stenting, race-inclusive eGFR, and near-normal hemoglobin targets in kidney disease. Positive statistical evidence, subsequent clinical findings, and limitations are recorded separately. Clinical reversal and unnecessary exposure do not establish individual injury. The knee lavage entry distinguishes related procedures; vertebroplasty has evidence of benefit in a selected population; renal artery stenting concerns routine use in the trial population; anemia evidence spans different populations and does not condemn all anemia treatment. Moved the existing Reuben perioperative analgesia case to Surgery. All other existing cases and Top 6 are unchanged; no new forensic or other non-biomedical categories were added.

## Removal of Reuben case

Removed `reuben-postoperative-pain` at the editor’s request because its primary failure was fabricated patient data. Retained all other 59 records, the 12 categories and the Top 6. No other cases were re-audited.

## Removal of Surgery category

Removed knee lavage and vertebroplasty, and removed the Surgery category at the editor’s request because these cases are less illustrative of the central statistical issue. Retained all other 57 records, 11 categories, and the Top 6 without changes or re-audit.

## Epidemiology expansion

Added four cases: social-network contagion (depression and obesity combined), coffee and pancreatic cancer, induced abortion and breast cancer, and Bendectin birth-defect allegations. The first two are methodological/public-information examples without established individual injury; social influence itself is not ruled out. Bendectin withdrawal involved litigation and publicity as well as contested safety evidence; the hospitalization trend does not establish causation. Original and follow-up sources are distinguished in the CSV. No existing cases were changed or re-audited. Top 6 remains unchanged.

## Epidemiology curation

Removed Bendectin at the editor’s request. Added handedness and longevity, infant nighttime lighting and myopia, historical personality-based cancer mortality risk estimation, and Type A behavior and coronary disease. The first two are public-information and methodological cases without documented individual injury; the personality research includes retracted work and is not solely a statistical-method failure; the Type A claim has documented tobacco-industry involvement and inconsistent replication. Original and follow-up evidence are recorded separately. Cat ownership and schizophrenia was not included because evidence remains mixed. All other 60 existing records and Top 6 remain unchanged, without a new audit. That edition contained 64 records, including seven epidemiology cases.

## Removal of Epidemiology category

Removed all seven standalone Epidemiology records and the corresponding category at the editor’s request, as the collection prioritizes substantial harm over striking but less directly harmful research claims. All other 57 records, 11 fields, and the Top 6 are unchanged and were not re-audited. This does not remove epidemiological evidence from records in other fields.

## Statistical diagnostics expansion

Added 23andMe (2013), Inova MediMap, Correlogic OvaCheck and CardioDx Corus CAD to existing categories. Duke and Theranos were already present and remain unchanged. Top 6 and all other records retained. Exact statistical algorithms for 23andMe and Inova were not verified; regulatory risk is distinguished from documented injury.

## Top 6 update

Replaced CARET with the existing mercury/autism case in Top 6; CARET remains in Nutrition. Renamed the existing featured Duke chemotherapy selection title to explicitly identify Duke Cancer Genomics. All 61 records and 11 categories remain.

The featured mercury/autism claim now describes the broader mercury-poisoning hypothesis and chelation treatment; vaccine-related studies remain in the supporting historical evidence.

## Terminology update

Reworded statistical claims to describe disease-risk estimation, diagnostic classification, or treatment selection directly. Standard statistical terms, source labels, URLs, and stable case IDs are retained.

Added four Autism cases: hyperbaric oxygen, intranasal oxytocin, microbiota transfer, and transcranial direct current stimulation. Top 6 unchanged.

## Additional psychiatry cases

Added schizophrenia plasmapheresis and depression fMRI biotypes. The former is a negative clinical trial; the statistical origin of the hypothesis was not verified. The latter is a methodological challenge in a different clinical population. Existing suicide risk scale entry and Top 6 remain unchanged.

## Removal of Nephrology category

Removed renal artery stenting, race-inclusive eGFR, and near-normal hemoglobin targets in kidney disease, along with the Nephrology category, at the editor’s request. Retained dialysis and plasmapheresis for schizophrenia in Psychiatry. All other records and the Top 6 are unchanged; no new evidence audit was performed.

## Eugenics and plain-language titles

Six historical research cases added; the broad sterilization and racial hierarchy entries remain as context. Specific historical studies are distinct from those umbrella records. All 64 existing titles reviewed for plain English; technical details and sources remain in the CSV. No comprehensive re-audit of existing evidence was performed.

## Cotton case removal

Removed the focal-infection surgery case at the editor’s request. The Top view now contains five entries; no replacement was selected. All other cases remain unchanged.

## Cancer and psychology expansion

Added three claims on cancer-prone personality, psychological cancer prevention and group therapy for metastatic breast cancer survival. The first two share a research program but concern distinct claims. Individual patient injury is not established for these additions. Existing cases and the five Top entries are unchanged.

## Latest removal

Removed schizophrenia plasmapheresis because the cited trial was negative and a statistical basis for an earlier positive claim was not established. Dialysis remains.
