# Classical Syriac Verbal Paradigms

This is a collection of verb paradigms in Classical Syriac, conforming to the [Paralex ](https://www.paralex-standard.org) standard. The metadata conforms to the [frictionless](https://frictionlessdata.io/) standard. Datafiles are encoded as `csv` files.

The dataset is is licensed under [CC BY-SA 4.0](http://creativecommons.org/licenses/by-sa/4.0/?ref=chooser-v1)

## Citation

Sims-Williams, Helen, and Karim, Shuan Osman. 2026. Classical Syriac Verbal Paradigms [Data set]. Zenodo. https://doi.org/10.5281/zenodo.25500709

## About Classical Syriac

Classical Syriac is a literary variety of Aramaic that developed from the dialect of Edessa. It is attested from the first century CE and emerged as a major literary language over the next two centuries. It was the principal written language of Syriac Christianity. It was used across a vast geographical area, from the eastern Mediterranean and Mesopotamia to Central Asia, India, and China, as a standardized literary language. Syriac literature encompasses a wide range of topics, including theology, philosophy, historiography, poetry, medicine, and translations of Greek scientific and philosophical works. Although its use as a secular literary medium declined after the spread of Arabic, Classical Syriac remains a liturgical and literary language among several Eastern Christian communities. 

Typologically, Classical Syriac exhibits features characteristic of Semitic languages, including root-and-pattern morphology, grammatical gender, a system of nominal states, and a verbal system organized around derived stems. Its constituent order is relatively flexible, with both verb-initial and subject-initial constructions widely attested. Several phonological processes in the early history of Syriac have shaped its general character: two developments in particular created a language characterized by (only) heavy syllables, rising sonority clusters, and the loss of the Semitic case system.

- Post-vocalic spirantization of the stops b, g, d, p, t, and k (cf. Arabic kitāb- ‘book’ and Syriac kθāβ-ā), as well as the word-initial analogical stopping of the fricatives β, ɣ, đ, x, φ, θ, is one example (cf. Arabic θalāθat- ‘three’ with Syriac tlāθā ‘three’). 
- Loss of short vowels in open syllables, including word-finally (cf. Arabic kataba ‘he wrote’ and Syriac kθaβ ‘he wrote’ and Arabic katabahā ‘he wrote it (f)’ and Syriac kaθβāh ‘he wrote it (f)’).

Other grammatical changes further separated Syriac from other Aramaic dialects. For instance, the definite article -ā developed into a general noun ending used in all non-predicative forms. Extensive contact with Iranic languages increasingly led to Iranic features in the grammar. Late Syriac already began to exhibit signs of an ergative construction, where the past participle agreed with the direct object, and the Agent was marked with the preposition l= ‘to, of’. These developments might reflect interference from spoken Aramaic or early Neo-Aramaic on the classical language.

## What is included in this dataset

Version 1.0 of this dataset includes paradigms of 467 verb lexemes, belonging to 300 biconsonantal or triconsonantal roots, and 6 binyanim (types of verb derived from the same root).

The six basic binyanim represented in this dataset are the *peal, pael, afel, ethpeel, ethpaal*, and *ettafal*.

A verb's inflectional pattern is primarily determined by its binyan and the inflection class of its root, in combination. Seven basic classes of root are represented in this dataset:

- *Sound roots*, which can be regarded as the 'default' class and have the highest type frequency.
- *I-ālap roots*, which have the glottal stop as the first consonant (first radical) of the root (represented as \<ʾ\>/[ʔ])
- *I-y roots*, which have \<y\>/[j] as their first radical (etymologically corresponding to [j] or [w]).
- *II-ālap roots*, which have the glottal stop as the second radical.
- *II-weak roots* (also known as 'hollow'), which have \<y\>/[j] or \<w\>/[w] as the second radical.
- *III-weak roots*, which have \<y\>/[j] as the third radical (etymologically corresponding to [j], [w], or [ʔ])
- *Geminate roots*, which have two rather than the usual three consonants.

In lexemes belonging to the *peal* binyan, there are two further distinctions of vowel quality which are partly orthogonal to the categories above:

- *a* or *e* in the past perfective subparadigm (traditionally labelled 'perfect')
- *a*, *e* or *o* in the future, irrealis and imperative subparadigm (traditionally labelled 'imperfect')

Each root's class and vowel patterns are represented in the table `roots.csv`. Each lexeme's binyan is represented in `lexemes.csv`.

Lexemes and roots were selected to represent the most common patterns of inflection. The dataset also includes a few minor lexical idiosyncracies beyond what is summarised above, and further variation introduced by predictable (morpho)phonological processes (e.g. assimilation of n-, vowel lowering before a guttural third radical; see *Analysis* below).

The roots and lexemes were chosen from those listed in the appendix of Thackston (1999). A few of these verbs are currently excluded as they exhibit further irregularities beyond what is described above, including verbs with more than 3 radicals, rare binyanim, and verbs with more than one root class (e.g. II-weak and III-weak at the same time).

Syriac verbs could also mark the person/number/gender of the object, but we do not represent object marking in this dataset.

Not all of the forms included in this dataset are directly attested. Some are hypothesised based on existing patterns. We have included such speculative forms where we can be reasonably confident that they would have existed. Nonetheless, it is possible that some errors remain. In a future version of this dataset, we hope to add frequency information for forms, which would also give an indication of their level of certainty. 

If you spot any errors in this dataset, please let us know at h.sims-williams [at] surrey.ac.uk, so that we can correct them in future versions.

## Sources

- Thackston, Wheeler, 1999. Introduction to Syriac: an elementary grammar with readings from Syriac literature. Ibex publishers, Maryland, USA.
- Lindgren, Lars J. 2006. Dukhrana Analytical Lexicon of the Syriac New Testament. https://www.dukhrana.com/lexicon/
- The Comprehensive Aramaic Lexicon. https://cal.huc.edu/

Our primary source for the data on verbal inflection was Thackston (1999). This has been supplemented with information from *Dukhrana* (Lindgren 2006) and the *Comprehensive Aramaic Lexicon* (Hebrew Union College‑Jewish Institute of Religion). Some of the forms in this dataset conflict with those listed by Thackston. In cases of disagreement between sources, we have included historically attested forms in preference to forms which are hypothesised but not attested.

Thackston (1999) was also the starting point for our analysis of the verbal forms, but our analysis and terminology departs from Thackston's in many respects. See *Analysis* below for further details of our analysis and how it should be interpreted.

## How the dataset was generated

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

### Pipeline

- For each of the lexemes listed in `lexemes.csv`:
    
    - The lexeme's root and binyan is looked up in `lexemes.csv`
    - The root's inflection class, perfect and imperfect vowel patterns, and radicals are looked up in `roots.csv`

- For each lexeme, for each of the cells listed in `cells.csv`:
    
    - The appropriate stem template for the inflection class, vowel pattern, binyan and cell are identified in `stems.csv` and applied to the lexeme's radicals
    - For nominal forms (participles, infinitives and imperfective indicative, traditionally labelled 'present'), nominal affixes applicable in the cell are identified in `nominal_affixes.csv` and added to the stem
    - Verbal affixes applicable in the cell are identified in `verbal_affixes.csv` and applied to the form

- This generates an *abstract form*, in which the effects of certain historical sound changes that have obscured otherwise transparent morphological relationships are reversed. (Note this is *not* a diachronic reconstruction; see below on the interpretation of the abstract form)
- A set of (quasi-)diachronic rules are then applied to the pre-form to produce a *morphological form*.
- A set of morphophonemic rules are then applied to the morphological form to generate the *phonological form*.
- A set of phonological rules are then applied to the phonological form to generate a *phonetic form* (surface form)

The value in the `analysis_tag` column indicates which of these four levels a given form belongs to. Notes in the `comments` column indicate which phonological processes have been applied in each form, relative to the previous level.

# Analysis

### Principles underlying the four levels of analysis
Given two surface variants v1 and v2 that can be attributed to a single underlying v, we used the following principles to decide whether to attribute the variation to quasi-diachronic, morphophonemic or phonetic rules:

- We attribute the variation to *phonetic rules* when v1 and v2 are in complementary distribution that is entirely determined by phonetic environment (i.e. v1 and v2 are *allophones* of the *phoneme* v; the distinction between them is represented only in the phonetic form)
- We attribute the variation to *morphophonemic rules* when v1 and v2 are in complementary distribution that is determined by a combination of phonetic environment and morphological restrictions (e.g. phonetically conditioned variation that only occurs with a particular stem, affix, or in a particular wordclass such as verbs). I.e. v1 and v2 are *allomorphs* of the *morpheme* v; the distinction between them is represented only in the phonetic and phonological forms)
- We attribute the variation to *quasi-diachronic rules* when v1 and v2 are in somewhat complementary distribution that can't be fully captured by any combination of phonetic and/or morphological restrictions. I.e. v1 and v2 are reflexes of the same reconstructed element; the distinction between them is therefore represented in the phonetic, phonological and morphological forms, but not in the abstract form. (But see caveats below on the interpretation of the abstract form, which is not intended to be a diachronic reconstruction).

This is by no means the only possible analysis of the data, and by representing the forms in this way we do not intend to imply commitment to any particular phonological theory. Rather, the four layers are supposed to encapsulate regular synchronic correspondences at different levels of generality that speakers *could* in principle notice and productively extend, although they don't necessarily. The ordering of the rules does not necessarily reflect the diachronic order they were introduced in. 

### Abstract form
The 'abstract form' is an abstraction in which variation introduced by diachronic processes that are no longer active in the synchronic grammar, but are still somewhat systematic, have been removed. It doesn't necessarily reflect the analysis speakers make, and it is not a reconstruction, because the form may never have existed, and it does not take comparative evidence from other Semitic languages into account. It would be inappropriate to reconstruct many forms in the dataset because they were later formations with no direct ancestor in the proto language, yet we still generate an abstract form in which diachronically introduced variation in the individual elements of the form has been removed. Sometimes historically identical elements have diverged to the extent that they cannot be systematically related to each other through internal evidence alone, due to sound changes and/or analogical changes – in such cases they are analysed as different elements in the abstract form.

Our analysis of the abstract form is just one reasonable analysis, but other equally plausible analyses may be possible.

Some (but not all) of our rules correspond loosely to sound changes that actually took place, but we do not necessarily implement them in the way they actually occurred. For example, we have no way of modelling later analogical changes in the scripts that generate our dataset, so we sometimes build in the effect of exceptions created later by analogy as a condition on the corresponding quasi-diachronic rule. The ordering of our rules should not be taken to imply any diachronic chronology or that the intermediate forms ever actually existed.

## Morphosyntactic analysis

- The labels 'perfect', 'imperfect' and 'present' which are traditionally used to describe the Syriac paradigm, here correspond to the perfective indicative, future/irrealis, and imperfective indicative, respectively (see `features-values.csv` for our feature analysis).
- We do not represent object marking in this dataset.
- Masculine and feminine gender will be treated as syncretic for 1st person forms, and singular imperatives (traditionally 'common gender'). The traditional 'imperfect' has both future and irrealis values, which are treated as two syncretic subparadigms here.
- The six common binyanim of Syriac verbal roots (_peal_, _pael_, _afel_, _ethpeel_, _ethpaal_ and _ettafal_) are formally predictable from each other, and their functional relationships are somewhat predictable (see below). However, not every binyan is found for every root, and the semantics of related binyanim are not fully interpredictable. Therefore, binyanim of the same root are treated in this dataset as independent lexemes.

| Binyan  | Prototypical value           |
| ------- | ---------------------------- |
| peal    | Unmarked                     |
| pael    | factitive                    |
| afel    | causative                    |
| ethpeel | reflexive/passive/ingressive |
| ethpaal | reflexive/passive, factitive |
| ettafal | reflexive/passive, causative |

- Certain cells have multiple alternative forms: e.g. the 3rd plural forms of the perfective indicative can appear either with or without the suffixes _-un_, _-ēn_. These are represented as overabundant forms, and are labelled as 'alternative forms' in the column `overabundance_tag` in `forms.csv`.
- A range of lexemes (roots and binyanim) have been chosen to illustrate the main inflectional patterns of the Syriac verb, but they are not exhaustive (see _What is included in this dataset_ above).

## Orthography

In the table `forms.csv`, forms are given in two different transcription conventions:
- In the columns `phon_form` and `analysed_phon_form`, the transcription is in a version of IPA which is space-separated and avoids combining characters.
- Descriptions of the characters in this transcription are found in `sounds.csv`, along with correspondences to IPA characters. The transcription and labels follow CLTS (bipa):

    Johann-Mattis List, Cormac Anderson, Tiago Tresoldi, Christoph Rzymski, & Robert Forkel. (2024). CLTS. Cross-Linguistic Transcription Systems (v2.3.0) [Data set]. Zenodo. https://doi.org/10.5281/zenodo.10997741 
- In the columns `orth_form` and `analysed_orth_form`, the transcription follows Thackston (1999). We depart from Thackston's orthography in representing spirantisation consistently wherever it occurs, while Thackston only represents it occasionally. Descriptions of the characters in the orthographic transcription are found in `graphemes.csv`.
- Correspondences between the two transcription systems are found in both `sounds.csv` and `graphemes.csv`.
- in `analysed_orth_form` and `analysed_phon_form`, the character \<-\> is used as a morphological separator. Note we do not use the standard separator character for paralex datasets (\<+\>).

## Phonological analysis

### Quasi-diachronic rules

1. **Vowel-glide-vowel contraction**
    - aja > a:
    - ajɛ > e:
    - ɛjɛ > i:
    - ɛju: > o:
2. **Historical spirantisation**: following a vowel, the stops b, g, d, p, k, t become fricatives.
3. **Assimilation of n**: n assimilates fully to any following consonant.
4. **Loss of stem-initial glottal stops intervocalically**: VʔV > VV
5. **ɛj > i:j** syllable finally
6. **Reduction of -in**: the plural suffix _-in_ reduces to _-n_ following stem-final ɛj.
7. **Vowel reduction**: any short vowel in an open syllable is deleted. This is applied regressively, with resyllabification and re-application after each step. 
NB in our implementation, vowel reduction is blocked where it would otherwise produce a syllabic glottal stop in certain categories: unprefixed _afel_ forms of II-weak roots, and imperatives and passive participles _peal_ forms of I-ālap roots. Also, in forms that contain the optional suffixes _-un_ or _-ēn_, vowel reduction is applied to the stem, before adding the suffix.
8. **Lowering before guttural radicals** ɛ > a within a stem before a guttural third radical h, ħ, r, ʕ, or ʔ

### Morphophonemic rules

9. **Metathesis**: in _ethpeel and ethpaal_ binyanim, the dental of the prefix _ɛt-_ metathesises with stem-initial sibilants (s, z, ʃ, sˠ), followed by voicing and velarisation assimilation of the dental.
10. **Simplification of double consonants**: in geminate stems of the _pael_ and _ethpaal_ binyanim, a double consonant becomes a long consonant (CC > C:).
11. **Loss of double consonants** at a word boundary within a verbal stem.
	
### Phonological rules

12. **Prosthesis**: ʔ , j, w in a syllable nucleus vocalise to e, i:, u: respectively.
13. **Synchronic spirantisation** following a vowel, the stops b, g, d, p, k, t become fricatives. This applies synchronically as well as historically, including over word boundaries.
14. **Final glide deletion** i:j is realised as i: word-finally.
15. **Glottal stop deletion** ʔ is not realised unless double or geminate (ʔː).
16. **Simplification of a:a**: a:a > a:
