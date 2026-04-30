# IUCN Red List — Marine Mammals Data Pipeline

 

Analysis of marine mammal conservation status using the [IUCN Red List of Threatened Species](https://www.iucnredlist.org/). Raw species data is wrangled into a normalized relational schema and queried to identify threatened species patterns across taxonomic families.

 

Completed as coursework in the Graduate Certificate in Biological Data Science program at Arizona State University.

 

---

 

## Project Structure

 

| File | Description |

|------|-------------|

| `IUCN_Phase2_DataWrangling.ipynb` | Jupyter notebook: ETL pipeline transforming raw IUCN exports into normalized CSVs |

| `IUCN_Phase3_DataWrangling.pdf` | PDF export: MySQL database queries and visualization (see note below) |

| `Family.csv` | Output: unique taxonomic families |

| `Genus.csv` | Output: genus-to-family mapping |

| `Species.csv` | Output: species with IUCN threat category |

| `Country.csv` | Output: species-to-country occurrence mapping |

 

---

 

## What This Project Does

 

### Phase 2 — Data Wrangling (Jupyter Notebook)

 

Two raw CSV exports from the IUCN Marine Mammals Global Species Database are transformed into four normalized tables suitable for loading into a relational database.

 

**Input files:**

- `IUCNHierarchyAndExtinction.csv` — taxonomic hierarchy and Red List assessment data per species

- `IUCNSpeciesCountryOccurances.csv` — country-level occurrence records per species



**Transformations:**

- Extracted unique families and genera to create normalized lookup tables

- Selected relevant species attributes (taxon ID, genus, species name, common name, threat category)

- Cleaned country occurrence data and built a composite-keyed species-country mapping table

- All output CSVs use UTF-8-BOM encoding for cross-platform compatibility



**Output schema:**

 

```

Family (family_name)

  └── Genus (genus_name, family_name)

        └── Species (taxonid, genus_name, species_name, friendly_name, category)

              └── Country (taxonid, country)

```

 

### Phase 3 — Database Queries & Visualization (PDF)

 

The four output CSVs were loaded into a local MySQL database (`iucn_redlist`). SQL queries were written to analyze conservation status across taxonomic families, and results were visualized in Python using matplotlib.

 

**Key query:** Count of threatened species (CR, EN, VU) per family using a three-table JOIN across Species, Genus, and Family.

 

**Finding:** MUSTELIDAE (28.3%) and DELPHINIDAE (17.4%) account for nearly half of all threatened marine mammal species in the dataset.

 

> **Note:** Phase 3 requires a local MySQL instance with the schema loaded. The PDF export preserves the full output including query results and the final pie chart visualization.

 

---

 

## Skills Demonstrated

 

- **Python / pandas** — data loading, deduplication, column renaming, CSV export

- **Relational database design** — schema normalization, foreign key relationships, composite keys

- **SQL** — multi-table JOINs, GROUP BY aggregation, WHERE filtering on categorical values

- **Python / matplotlib** — visualization of query results from a live database connection

- **Reproducible science principles** — transparent, step-by-step data preparation in a documented notebook



---

 

## Source Data

 

IUCN Red List of Threatened Species. Downloaded from the [IUCN Red List website](https://www.iucnredlist.org/), Marine Mammals group. Data not included in this repository due to IUCN terms of use — export requires a free account at iucnredlist.org.
