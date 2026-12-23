Data set name: Classical Syriac Verbal Paradigms

Citation (if available): Sims-Williams, Helen, and Karim, Shuan Osman. 2026. Classical Syriac Verbal Paradigms [Data set]. Zenodo. https://doi.org/10.5281/zenodo.25500709

Data set developer(s): Helen Sims-Williams and Shuan Osman Karim

Data sheet author(s): Helen Sims-Williams

Others who contributed to this document: N/A

# Motivation

**For what purpose was the dataset created?**

This dataset was created as part of the project [_Predicting Language Evolution: Analogy in morphological change_](https://www.smg.surrey.ac.uk/projects/predicting-language-evolution/).

From the point of view of this project, the purpose of the dataset was to provide input for a computational model which would generate a set of possible morphological changes in the language, to be compared against diachronic evidence, to test hypotheses about factors influencing morphological change. 

To maximise the usefulness of the data for other projects and research questions, we have made it publicly available under a [CC BY-SA 4.0](http://creativecommons.org/licenses/by-sa/4.0/?ref=chooser-v1) licence, conforming to the [Paralex ](https://www.paralex-standard.org) standard. The metadata conforms to the [frictionless](https://frictionlessdata.io/) standard.

**Who created the dataset (for example, which team, research group) and on behalf of which entity (for example, company, institution, organization)?**

The dataset was created by Helen Sims-Williams ([Surrey Morphology Group](https://www.smg.surrey.ac.uk/), University of Surrey, UK) and Shuan Osman Karim ([Endangered Languages Documentation Programme](https://www.eldp.net/), Berlin, Germany).

**Who funded the creation of the dataset?** 

This dataset was created for the project [_Predicting Language Evolution: Analogy in morphological change_](https://www.smg.surrey.ac.uk/projects/predicting-language-evolution/), funded by the [Leverhulme Trust](https://www.leverhulme.ac.uk/) under grant number RG7530.

# Composition

Paralex datasets document paradigms of inflected forms.

**Are forms given as orthographic, phonetic, and or phonemic sequences ?**

In the table `forms.csv`, forms are given both as orthographic sequences (in the columns `orth_form` and `analysed_orth_form`) and as phonetic/phonemic sequences (in the columns `phon_form` and `analysed_phon_form`). The relevant level of analysis is indicated in the column `analysis_tag`. 

**How many instances are there in total?**

- Number of inflected forms: 31307 forms, each represented at 4 levels of analysis (phonetic, phonological, morphological, abstract)
- Number of lexemes: 467
- Number of roots: 300
- Maximal paradigm size in cells: 61

**Language varieties** 

-   BCP-47 language tag: syc
-   Language variety description: Classical Syriac, a standardised form of Aramaic based on the dialect of Edessa.

**Does the data pertain to specific dialects, geographical locations, genre, etc ?**

The version documented here was used in approximately the 4th-8th centuries CE as a literary language by Aramaic-speaking Christian communities.

**Does the dataset contain all possible instances or is it a sample (not necessarily random) of instances from a larger set?** 

The dataset represents a sample of verbal lexemes in the  language, based on those listed in the appendix of Thackston (1999):
>Thackston, Wheeler, 1999. Introduction to Syriac: an elementary grammar with readings from Syriac literature. Ibex publishers, Maryland, USA.

For further details of what is and is not included, see `readme.md`.

**Is any information missing from individual instances?** 

For simplicity of presentation, object marking is not currently represented in the dataset.

**Are there any errors, sources of noise, or redundancies in the dataset?** 

Not all forms in the dataset are directly attested. This is an inevitability when working with historical varieties of languages, due to data sparsity. Therefore, some forms are hypothesised based on existing patterns. We have only included forms which, in our judgement, can be expected to have existed with a high degree of certainty. Currently, no distinction is made in the dataset between attested and speculative forms. In a future version, we hope to add frequency information which would make it possible to distinguish different levels of certainty.

**Is the dataset self-contained, or does it link to or otherwise rely on external resources (for example, websites, tweets, other datasets)?**

The dataset is self-contained.

**If linking to vocabularies from other databases (such as databases of features, cells, sounds, languages, or online dictionaries), were there any complex decisions in the matching of entries from this dataset to those of the vocabularies (eg. inexact language code) ?** No.

**Does the dataset contain data that might be considered confidential (for example, data that is protected by legal privilege or by doctor-patient confidentiality, data that includes the content of individuals' non-public communications)?** No.

**Does the dataset contain data that, if viewed directly, might be offensive, insulting, threatening, or might otherwise cause anxiety?** No.


# Collection process.

**What is provenance for each table (lexemes, cells, forms, frequencies, sounds, features), as well as for segmentation marks if any ? Are any information derived from other datasets ?**

Our sources were:

- Thackston, Wheeler, 1999. Introduction to Syriac: an elementary grammar with readings from Syriac literature. Ibex publishers, Maryland, USA.
- Lindgren, Lars J. 2006. Dukhrana Analytical Lexicon of the Syriac New Testament. https://www.dukhrana.com/lexicon/
- The Comprehensive Aramaic Lexicon. https://cal.huc.edu/

Our primary source for the data on verbal inflection was Thackston (1999). This has been supplemented with information from *Dukhrana* (Lindgren 2006) and the *Comprehensive Aramaic Lexicon* (Hebrew Union College‑Jewish Institute of Religion). Some of the forms in this dataset conflict with those listed by Thackston. In cases of disagreement between sources, we have included historically attested forms in preference to forms which are hypothesised but not attested.

The analysis and segmentation is our own, using Thackston (1999) as a starting point, but departing from Thackston's analysis in many ways. See `readme.md` for further details.


**How were paradigms separated between lexemes (eg. in the case of homonyms or variants) ? What theoretical or practical choices were made ?**

This was not an issue as there were no homonymous lexemes in this dataset.

**How was the paradigm structure (set and labels of paradigm cells) decided ? What theoretical or practical choices were made ?**

For the morphosyntactic analysis, it was decided to use the terminology of modern typological research rather than the traditional terminology used in the Syriac grammatical tradition, to maximise the usability of our dataset for typological research. In the `cells.csv` table we have included correspondences with the traditional labels for cells, and in `features-values.csv` we include comments on how we have interpreted the traditional terminology.

We decided to represent cases of local neutralisation of morphosyntactic contrasts as systematic syncretism. Masculine and feminine gender were treated as syncretic for 1st person forms, and singular imperatives (traditionally 'common gender'). The traditional 'imperfect' has both future and irrealis values, which are treated as two syncretic subparadigms in this dataset. We believe this makes the mapping between meanings and forms more transparent than creating additional, neutralised values for morphosyntactic features (such as common gender).

The dataset includes six common _binyanim_ (types of verb derived from the same root): _peal_, _pael_, _afel_, _ethpeel_, _ethpaal_ and _ettafal_. These are formally predictable from each other, and their functional relationships are somewhat predictable (see below). However, not every binyan is found for every root, and the semantics of related binyanim are not fully interpredictable. Therefore, binyanim of the same root are treated in this dataset as independent lexemes, rather than using inflectional features like voice, transitivity, or causativity. Note that the _ethpeel_, _ethpaal_ and _ettafal_ are lexically mediopassive, so participles that are described in `forms.csv` as morphosyntactically active are semantically middle or passive. These binyanim lack dedicated passive participles.

| Binyan  | Prototypical value           |
| ------- | ---------------------------- |
| peal    | Unmarked                     |
| pael    | factitive                    |
| afel    | causative                    |
| ethpeel | reflexive/passive/ingressive |
| ethpaal | reflexive/passive, factitive |
| ettafal | reflexive/passive, causative |

**What is the expertise of the contributors with the documented language ?**

[Helen Sims-Williams](https://www.surrey.ac.uk/people/helen-sims-williams) is a historical linguist and morphologist. She is a research fellow in the Surrey Morphology Group, University of Surrey, UK, holds a PhD in Linguistics from the University of Oxford, and has published on various aspects of morphological change, particularly analogical change. She has led the development of this dataset and the analysis presented in it, using the sources described in this datasheet and in `readme.md`, with extensive guidance and input from  Karim.

[Shuan Osman Karim](https://www.shuanosmankarim.com/) is a historical linguist with expertise in language documentation and historical and modern languages of the Middle East, particularly focussing on Iranic languages, but also including Semitic languages such as Syriac and Akkadian. He is currently based with the Endangered Languages Documentation Project, Berlin, and has previously held research fellowships at the Universities of Cambridge (UK) and Würzburg (Germany). He holds a PhD in Linguistics from Ohio State University, and has published on a variety of topics in historical linguistics, Iranian and Semitic languages.

**How was the data collected (for example, manual human curation, generation by software programs, software APIs, etc)?** How were these mechanisms or procedures validated?


The table `cells.csv` gives a morphosyntactic description of each cell in the Syriac verbal paradigm, and equivalent descriptions of each cell using the traditional terminology of the Syriac grammatical tradition. This table is generated by the script `generate_cells.py`.

The table `forms.csv` has been generated automatically using the script `generate_forms.py`, using information in the following tables, which are part of the paralex dataset and found in the folder `paralex_data`:

- `roots.csv`
-  `lexemes.csv`
- `sounds.csv`
- `graphemes.csv`

In addition, `generate_forms.py` uses the following tables which are not part of the paralex dataset (found in enclosing folder):

- `stems.csv`
- `verbal_affixes.csv`
- `nominal_affixes.csv`

Further details of this process are given in `readme.md`.

The procedure was initially tested on a smaller subset of lexemes, chosen to represent exhaustively the different root classes, binyanim, and vowel patterns included in the dataset. The full output for these lexemes was inspected and validated manually during the development of the scripts, using an app that we created to inspect the output paradigms visually. When the analysis and development of the scripts were completed, the full set of lexemes' paradigms were generated. This additional output was validated by checking a subset of representative forms. 

It is possible that some errors remain in the dataset. We ask for any errors found to be brought to our attention at h.sims-williams [at] surrey.ac.uk, so that we can correct them in future versions.

**If the dataset is a sample from a larger set, what was the sampling strategy (for example, deterministic, probabilistic with specific sampling probabilities)?**
    
Lexemes and roots were selected to represent the most common patterns of inflection.

The roots and lexemes were chosen from those listed in the appendix of Thackston (1999). A few of these verbs are currently excluded as they exhibit more complex irregularities which we did not have time to accommodate, including verbs with more than 3 radicals, rare binyanim, and verbs with more than one root class (e.g. II-weak and III-weak at the same time).

**Who was involved in the data collection process (for example, students, crowdworkers, contractors) and how were they compensated (for example, how much were crowdworkers paid)?**

Nobody other than the authors was involved in data collection.

**Over what timeframe was the data collected?** The dataset was created between 2024-2026, using secondary sources described above and in `readme.md`.

**Were any ethical review processes conducted (for example, by an institutional review board)?** No ethical review processes were required.

# Preprocessing/cleaning/labeling.

**How were frequencies measured ?** Frequencies are not currently included.

**How were the inflected forms obtained ?**  They were generated automatically by software, as described above, and documented in more detail in `readme.md`. The software has been made publicly available with the dataset. 

**How were the phonological or phonemic transcriptions obtained ?**  They were generated automatically by software, as described above, and documented in more detail in `readme.md`. The software has been made publicly available with the dataset. 

**If relevant, how were the forms segmented ?** The forms were generated by being built out of smaller parts (stems, prefixes, suffixes), according to our own manual analysis, and segmentation marks were introduced between these parts in the analysed forms.

**Was any preprocessing/cleaning/labeling of the data done (for example, discretization or bucketing, tokenization, part-of-speech tagging, SIFT feature extraction, removal of instances, processing of missing values, cleaning of labels, mapping between vocabularies, etc)?** N/A

# Uses

**Has the dataset been used for any published work already?** Not yet. It is being used for work in progress as part of the project [_Predicting Language Evolution: Analogy in morphological change_](https://www.smg.surrey.ac.uk/projects/predicting-language-evolution/), funded by the [Leverhulme Trust](https://www.leverhulme.ac.uk/) under grant number RG7530. 

**Is there a repository that links to any or all papers or systems that use the dataset?** No

**What (other) tasks could the dataset be used for?** It could contribute to various questions in typological research or the study of morphology or language change, or for NLP research, or it could be used to create pedagogical tools for learning/teaching Aramaic verb inflection.

**Is there anything about the composition of the dataset or the way it was collected and preprocessed/cleaned/labeled that might impact future uses?** N/A

**Are there tasks for which the dataset should not be used?** No

# Distribution.

**Will the dataset be distributed to third parties outside of the entity (for example, company, institution, organization) on behalf of which the dataset was created?** The dataset is publicly available under a [CC BY-SA 4.0](http://creativecommons.org/licenses/by-sa/4.0/?ref=chooser-v1) licence.

**How will the dataset be distributed (for example, tarball on website, API, GitHub)?** The dataset is hosted on GitHub and archived on zenodo. https://doi.org/10.5281/zenodo.25500709

**When will the dataset be distributed?** The dataset was published on 23 December 2026.

**Will the dataset be distributed under a copyright or other intellectual property (IP) license, and/or under applicable terms of use (ToU)?** The dataset is distributed under a [CC BY-SA 4.0](http://creativecommons.org/licenses/by-sa/4.0/?ref=chooser-v1) licence.

**Have any third parties imposed IP-based or other restrictions on the data associated with the instances?** No

**Do any export controls or other regulatory restrictions apply to the dataset or to individual instances?** No

# Maintenance

**Who will be supporting/hosting/maintaining the dataset?** Helen Sims-Williams is responsible for maintaining the dataset. It is hosted on GitHub and archived on Zenodo.

**How can the owner/curator/manager of the dataset be contacted (for example, email address)?** h.sims-williams [at] surrey.ac.uk

**Is there an erratum?** The current version of the dataset is 1.0. Any errors found will be corrected in future versions. We do not plan to publish an erratum, but the commit history will be available on the git repository.

**Will the dataset be updated (for example, to correct labeling errors, add new instances, delete instances)?** Helen Sims-Williams will update the dataset on an ad-hoc basis, as time and research funding allows.

**If the dataset relates to people, are there applicable limits on the retention of the data associated with the instances (for example, were the individuals in question told that their data would be retained for a fixed period of time and then deleted)?** N/A

**Will older versions of the dataset continue to be supported/hosted/maintained?** Older versions of the dataset will be archived on Zenodo and will remain available. 

**If others want to extend/augment/build on/contribute to the dataset, is there a mechanism for them to do so?** Others are free to build on the dataset under the [CC BY-SA 4.0](http://creativecommons.org/licenses/by-sa/4.0/?ref=chooser-v1) licence, which requires that the original authors are credited, changes made are indicated, and that the dataset or resource created is distributed under the same licence as the original. We do not have the capacity to validate or verify any dataset created in this way.
