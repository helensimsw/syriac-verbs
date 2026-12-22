# -*- coding: utf-8 -*-

"""
Generate full paradigms for Classical Syriac verbs.
"""

import pandas as pd

"""
Loading resources
"""
path = 'paralex_data/'

lexemes = pd.read_csv(path + "lexemes.csv", index_col = 'lexeme_id')
roots = pd.read_csv(path + "roots.csv", index_col = 'root_id')
stems = pd.read_csv("stems.csv") # Read stems
affixes = pd.read_csv("verbal_affixes.csv") # Read affixes
nominal_affixes = pd.read_csv("nominal_affixes.csv") # Read nominal affixes
sounds = pd.read_csv(path + 'sounds.csv', index_col = 'sound_id')
sounds_dict = sounds["thackston1999introduction"].to_dict()
sounds_dict['-'] = '-'
df = pd.read_csv(path + 'graphemes.csv')
graphemes = dict(zip(df["grapheme_id"], df["sound"]))
graphemes['-'] = '-'

"""
Define basic properties of lexemes and cells
"""

def radicals(lexeme_id):
	# return the three radicals of a lexeme
	root_id = lexemes.at[lexeme_id, 'root']
	return tuple(roots.loc[root_id, ['radical_1', 'radical_2', 'radical_3']])
	
def perfect_vowel_pattern(lexeme_id):
	# return the vowel class of a lexeme in the perfect subparadigm
	root_id = lexemes.at[lexeme_id, 'root']
	return roots.loc[root_id, 'perfect_vowel_pattern']
	
def imperfect_vowel_pattern(lexeme_id):
	# return the vowel class of a lexeme in the imperfect (i.e. fut/irr) subparadigm
	root_id = lexemes.at[lexeme_id, 'root']
	return roots.loc[root_id, 'imperfect_vowel_pattern']	
	
def inflection_class(lexeme_id):
	# return the inflection class of a lexeme
	root_id = lexemes.at[lexeme_id, 'root']
	return roots.loc[root_id, 'inflection_class']
	
def binyan(lexeme_id):
	# Return the binyan of a lexeme	
	return lexemes.at[lexeme_id, 'binyan']
	
def properties(cell):
	# Return cell as a list of morphosyntactic values
	return cell.split('.')
	
"""
Functions for generating morphological forms
"""	
	
def fill_template(radicals, stem):
	# fill out stem template with the supplied radicals
	return "".join(
		radicals[int(c) - 1] if c in "123" else c
		for c in stem
	) 

def has_values(morphosyntactic_values, cell_values):
	# returns true iff morphosyntactic_values is a subset of morphosyntactic values in cell
	return set(morphosyntactic_values).issubset(set(cell_values))

def most_specific_stem(candidates, cell):
	# Candidates: filtered copy of stems dataframe
	# Returns the stem which has the most specific morphosyntactic_specification that matches the target cell
	cell_values = cell.split('.')
	qualifying_values = 0
	best_index = None
	specs = list(candidates['morphosyntactic_specification'])
	for i in range(len(specs)):
		spec = specs[i].split(';')
		for s in spec:
			morphosyntactic_values = s.split('.')
			if len(morphosyntactic_values) > qualifying_values and has_values(morphosyntactic_values, cell_values): 
				qualifying_values = len(morphosyntactic_values)
				best_index = i
	if isinstance(best_index, int): return list(candidates['stem_pattern'])[best_index]
	
def get_stem(lexeme_id, cell):
	# Return appropriate stem
	binyan = lexemes.at[lexeme_id, 'binyan']
	root = lexemes.at[lexeme_id, 'root']
	IC = inflection_class(lexeme_id)
	candidates = stems.copy()
	# Identify appropriate vowel pattern restrictions for cell
	if any([feat in cell.split('.') for feat in ('fut', 'irr', 'imp')]):
		vowel_pattern = imperfect_vowel_pattern
	elif 'pfv' in cell.split('.'):
		vowel_pattern = perfect_vowel_pattern
	try:
		v_pattern = vowel_pattern(lexeme_id)
		# Filter out stems with non-matching vowel pattern
		candidates = candidates[[True if pd.isna(x) else (x == v_pattern) for x in candidates['vowel_pattern']]]		
	except: pass
	# Filter out stems that are restricted to a different root
	candidates = candidates[[True if pd.isna(x) else (x == root) for x in candidates['root']]]
	# Filter stems to ones which match the morphosyntactic values of cell
	cell_values = cell.split('.')
	candidates = candidates[
			[
				any([has_values(spec.split('.'), cell_values) for spec in specs.split(';')]) 
				for specs in 
				candidates['morphosyntactic_specification']
			]
		]
	# Now narrow it down by root, binyan, and inflection class
	if ((candidates['root'] == root) & (candidates['binyan'] == binyan)).any(): # is there any qualifying stem for this root and binyan?
		candidates = candidates[(candidates['root'] == root) & (candidates['binyan'] == binyan)]
	elif ((candidates['inflection_class'] == IC) & (candidates['binyan'] == binyan)).any(): # If not, is there any qualifying stem for this inflection class and binyan?
		candidates = candidates[(candidates['inflection_class'] == IC) & (candidates['binyan'] == binyan)]
	else: # If not, follow sound verb (i.e. default)
		candidates = candidates[(candidates['inflection_class'] == 'sound') & (candidates['binyan'] == binyan)]
	# Now choose most morphosyntactically specific stem
	stem = most_specific_stem(candidates, cell)	
	# fill in with appropriate radicals
	return fill_template(radicals(lexeme_id), stem)


def get_affixes(cell, affix_df = affixes):
	# Return appropriate affixes
	# When a qualifying set of affixes (prefix and/or suffix) is found, it is returned (not cyclical)
	# If more than one affix set qualifies, it'll return them both
	# Returns namedtuples
	results = []
	for row in affix_df.itertuples():		
		specs = row.morphosyntactic_specification.split(';')
		if any([has_values(spec.split('.'), cell.split('.')) for spec in specs]):
			results.append(row)
	return results

	
def create_forms(lexeme_id, stem, affixes):
	# Put stem and affixes together
	result = []
	affixes = [affix_set for affix_set in affixes if (pd.isna(affix_set.restrict_to_classes) or inflection_class(lexeme_id) in affix_set.restrict_to_classes.split(','))] # Filter out affixes that have class restrictions not including the current lexeme's class
	affixes = [affix_set for affix_set in affixes if (pd.isna(affix_set.restrict_to_binyanim) or binyan(lexeme_id) in affix_set.restrict_to_binyanim.split(','))] # Filter out affixes that have binyan restrictions not including the current lexeme's binyan
	for affix_set in affixes:
		form = stem
		if not pd.isna(affix_set.prefix): form = affix_set.prefix + " - " + form
		if not pd.isna(affix_set.suffix): form = form + " - " + affix_set.suffix
		result.append(form)
	return result
	
def segment(form):
	# Infer the morphological structure of a form
	structure = form.split(' - ')
	if len(structure) >= 3:
		prefix = structure[0]
		stem = structure[1]
		suffix = ' - '.join(structure[2:])
	elif len(structure) == 2: # Assuming that suffixes will be shorter than stems
		stem_index = max(range(len(structure)), key=lambda i: len(structure[i])) # longest index
		stem = structure[stem_index]
		if stem_index == 0: prefix, suffix = ('', structure[1])
		elif stem_index == 1: prefix, suffix = (structure[0], '')
	elif len(structure) == 1: stem, prefix, suffix = (form, '', '')
	return (prefix, stem, suffix)
	
	
"""
Transliteration
"""	
	
def transliterate_to_IPA(form):
	characters = form.split(' ')
	new_characters = [graphemes[char] for char in characters]
	return ' '.join(new_characters)

def transliterate_from_IPA(form):
	characters = form.split(' ')
	new_characters = [sounds_dict[char] for char in characters]
	return ' '.join(new_characters)

"""
Phonological helper functions
"""

def get_description(segment): return sounds.loc[segment, 'label'].split(' ')

def get_segment(description):
	description = ' '.join(description)
	result = sounds.index[sounds['label'] == description].tolist()
	if not len(result) == 1: 
		print(result)
		raise ValueError('%s segment(s) matches description %s' % (len(result), description))
	return result[0]
	
def iter_chars(s):
	"""
	Iterate through space-separated characters of s, skipping '-'
	"""
	for unit in s.split(' '):
		if unit != "-":
			yield unit

def char_get(s, i):
	"""
	Return the i-th 'character' from s, where 'characters' are
	space-separated units and '-' units are skipped.
	"""
	return list(iter_chars(s))[i]
	
def char_set(s, i, value):
	"""
	Return a copy of s with the i-th 'character' set to value
	(where characters are space-separated units and '-' is skipped).
	Supports negative indexing (e.g. i = -1 for last character).
	"""
	# Split into units (including "-")
	units = s.split()
	# Build list of indices in `units` that correspond to "characters"
	char_indices = [idx for idx, u in enumerate(units) if u != "-"]
	if not char_indices:
		raise IndexError("no characters to index")
	# Normalise negative index
	n_chars = len(char_indices)
	if i < 0:
		i += n_chars
	if i < 0 or i >= n_chars:
		raise IndexError("character index out of range")
	# Find the underlying units index we need to change
	target_units_idx = char_indices[i]
	# Set that unit to the new value
	units[target_units_idx] = value
	# Rebuild the string, preserving spaces and "-" positions
	return " ".join(units)

"""
Phonological processes
"""

def is_vowel(char):
	return 'vowel' in get_description(char)
	
def syllabify(form):
	syllables = []
	vowel_pattern = [is_vowel(segment) for segment in iter_chars(form)]
	characters = list(iter_chars(form))
	syllable = ''
	i = len(characters)-1
	while i >= 0: 		
		syllable = ' ' + characters[i] + syllable # Add current character to beginning of syllable
		if vowel_pattern[i]: # Check if current character is a vowel
			if i == 0 or vowel_pattern[i-1]: # Current vowel is word-initial or preceded by another vowel
				syllables.insert(0, syllable[1:])
				syllable = ''
				i -= 1
			elif i == vowel_pattern.index(True): # current vowel is preceded only by consonants at  word-initial position (only situation where complex onsets are allowed)
				for j in range(i-1, -1, -1):
					syllable = ' ' + characters[j] + syllable
				syllables.insert(0, syllable[1:])
				i = -1
			else: # current vowel is preceded by a single consonant
				syllables.insert(0, characters[i-1] + syllable)
				syllable = ''
				i -= 2
		else: i -= 1
	return tuple(syllables)			
	
def spirantisation(form):
	# A stop following a vowel becomes a fricative
	descriptions = [get_description(char) for char in iter_chars(form)]
	for i in range(len(descriptions) - 1):
		if ('vowel' in descriptions[i] and 'stop' in descriptions[i+1] and # vowel followed by a stop
			'long' not in descriptions[i+1] and # But not a long/geminate stop
			'velarized' not in descriptions[i+1] and  # and not emphatic
			'uvular' not in descriptions[i+1] and # or q
			'glottal' not in descriptions[i+1] # or glottal stop
			):
			try:
				if descriptions[i+1] == descriptions[i+2]: continue # Two consecutive identical stops aren't spirantised
			except: pass
			new_description = [
				'dental' if f == 'alveolar' else 
				'fricative' if f == 'stop' else
				f 
				for f in descriptions[i+1]
				]
			form = char_set(
				form,
				i+1,
				get_segment(new_description)
				)
	return form

def is_light_open_syllable(syllable):
	final_segment = char_get(syllable, -1)
	description = get_description(final_segment)
	return ('vowel' in description and 'long' not in description)

def is_open_syllable(syllable):
	final_segment = char_get(syllable, -1)
	description = get_description(final_segment)
	return ('vowel' in description)

def is_vowel_initial(syllable):
	first_segment = char_get(syllable, 0)
	description = get_description(first_segment)
	return ('vowel' in description)

def reduce_vowel(form, i):
	# Reduce vowel of syllable at index i
	# Preserve placement of morphological boundary marker <->
	syllables = syllabify(form)
	if i < 0: i += len(syllables) # normalise indices
	counter = 0
	for j in range(i): counter += len(list(iter_chars(syllables[j])))
	for char in iter_chars(syllables[i]):
		if is_vowel(char):
			form = char_set(form, counter, 'X') # mark vowel to delete
			break
		else: counter += 1
	form = form.replace(' X', '')
	form = form.replace('X ', '')
	return form

def vowel_reduction(form, block_syllabic_alap = False):
	# Any short vowel in an open syllable is deleted
	# Applied regressively, with resyllabification after each step
	syllables = syllabify(form)
	i = 0
	while True:
		i -= 1
		try:
			current_syllable = syllables[i]
# 			print(current_syllable, is_light_open_syllable(current_syllable))
			if not is_light_open_syllable(current_syllable): continue
			if block_syllabic_alap and 'ʔ' in current_syllable: # Possible exception if current syllable is glottal stop initial
				try: previous_syllable = syllables[i-1]
				except IndexError: continue # Block if we are already at the 1st syllable.
			form = reduce_vowel(form, i) # reduce vowel
			syllables = syllabify(form)
			i += 1 # So the same index syllable will be tested again
# 			print(form)
		except IndexError: break
	return form

def metathesis(form):
	# Affects t of ethpeel and ethpaal, followed by a sibilant (s, z, š, ṣ)
	# ts > st, tš > št, tz > zd, tṣ > ṣṭ
	# Infer morphological structure
	prefix, stem, suffix = segment(form)
	# Apply metathesis to stem
	if stem.startswith('ɛ θ'): r1_index = 2
	elif stem.startswith('ʔ ɛ θ'): r1_index = 3
	else: return form # not ethpeel or ethpaal
	characters = list(iter_chars(stem))
	r1 = get_description(characters[r1_index])
	dental = get_description('t')
	if 'sibilant' not in r1: return form # et- not followed by a sibilant
	if 'voiced' in r1: dental = ['voiced' if f == 'voiceless' else f for f in dental] # voice assimilation
	if 'velarized' in r1: dental.insert(0, 'velarized') # velarisation assimilation
	stem = char_set(stem, r1_index-1, characters[r1_index]) # Move sibilant to 2nd position
	stem = char_set(stem, r1_index, get_segment(dental)) # Move dental to 3rd position
	return ' - '.join([e for e in [prefix, stem, suffix] if e != ''])

def gemination(form):
	# cc > c: of second radical in stem of geminate templates (pael, ethpaal)
	# Infer morphological structure
	prefix, stem, suffix = segment(form)
	# apply gemination to stem
	characters = list(iter_chars(stem))
	for i in range(1, len(characters)-1):
		description = get_description(characters[i])
		if not ('consonant' in description and 'long' not in description): continue
		if characters[i] == characters[i+1]:
			stem = char_set(stem, i, get_segment(['long'] + description))
			stem = char_set(stem, i+1, 'X')
			break	
	stem = stem.replace('X ', '')
	stem = stem.replace(' X', '')	
	return ' - '.join([e for e in [prefix, stem, suffix] if e != ''])
	
def prosthesis(form):
	# Vocalise y, w and ʿ interconsonantally or between a consonant and word boundary
	vocalisations = {'j':'i:', 'w':'u:', 'ʔ':'ɛ'}
	characters = list(iter_chars(form)) 
	vowel_pattern = [is_vowel(char) for char in characters]
	for i in range(len(characters)):
		if characters[i] not in vocalisations: continue
		qualifying_environment = (
			(i == 0 and not vowel_pattern[i+1]) or # Word-initial followed by a consonant
			(i == (len(characters)-1) and not vowel_pattern[i-1]) or # Word-final preceded by a consonant
			(not vowel_pattern[i-1] and not vowel_pattern[i+1])
		)
		if qualifying_environment:
			form = char_set(form, i, vocalisations[characters[i]])
	return form

def n_assimilation(form):
	# total assimilation of n preceding any other consonant
	characters = list(iter_chars(form)) 
	if 'n' not in characters: return form
	for i in range(len(characters)-1):
		if characters[i] == 'n' and not is_vowel(characters[i+1]):
			form = char_set(form, i, characters[i+1])
	return form

def lowering_before_gutturals(form, third_radical):
	# e > a before h, ḥ, ʿ, ʾ, r as r3
	# NB this is only going to work if the 3rd radical is not duplicated by the 1st or 2nd radical. I don't think this will be an issue.
	# Infer morphological structure
	prefix, stem, suffix = segment(form)
	# Apply guttural lowering to stem
	characters = list(iter_chars(stem))
	gutturals = ('h','ħ', 'r', 'ʕ', 'ʔ')
	for i in range(1, len(characters)):
		if characters[i] in gutturals and characters[i] == third_radical and characters[i-1] == 'ɛ':
			stem = char_set(stem, i-1, 'a')	
	return ' - '.join([e for e in [prefix, stem, suffix] if e != ''])

def vowel_glide_contraction(form):
	# aja > a:, ajɛ > e:, ɛjɛ > i:, ɛju: > o:
	characters = list(iter_chars(form))
	for i in range(1,len(characters)-1):
		if characters[i] == 'j':
			if characters[i-1] == 'ɛ': 
				if characters[i+1] == 'ɛ': # contract to i:
					form = char_set(form, i-1, 'i:')
					form = char_set(form, i, 'X')
					form = char_set(form, i+1, 'X')
				elif characters[i+1] == 'u:': # contract to o:
					form = char_set(form, i-1, 'o:')
					form = char_set(form, i, 'X')
					form = char_set(form, i+1, 'X')	
			elif characters[i-1] == 'a':
				if characters[i+1] == 'a': # contract to a:
					form = char_set(form, i-1, 'a:')
					form = char_set(form, i, 'X')
					form = char_set(form, i+1, 'X')
				elif characters[i+1] == 'ɛ': # contract to e:
					form = char_set(form, i-1, 'e:')
					form = char_set(form, i, 'X')
					form = char_set(form, i+1, 'X')				
	return form.replace('X ', '')

def ey_raising(form): 
	# ɛj > i:j syllable-finally
	syllables = syllabify(form)	
	characters = list(iter_chars(form))
	# Map from character -> character is syllable-final 
	syllable_end = []
	for syll in syllables:
		found_nucleus = False
		for char in list(iter_chars(syll)):
			if 'vowel' in get_description(char): 
				found_nucleus = True
				syllable_end.append(False)
			else: 
				if found_nucleus: syllable_end.append(True)
				else: syllable_end.append(False)
	# Apply raising		
	for i in range(len(characters)-1):
		if characters[i] == 'ɛ' and characters[i+1] == 'j' and syllable_end[i+1]:
			form = char_set(form, i, 'i:')
	return form
		
def glide_deletion(form): 
	# i:j > i: word-finally
	characters = list(iter_chars(form))
	if characters[-1] == 'j' and characters[-2] == 'i:':
		form = char_set(form, len(characters)-1, 'X')
	return form.replace(' X', '')

def degemination(form):
	# Double consonants become single at word boundaries within stems
	# Infer morphological structure
	prefix, stem, suffix = segment(form)
	# degeminate stem-initial or final consonants if they're at a word boundary
	characters = list(iter_chars(stem))
	if prefix == '':
		if 'consonant' in get_description(characters[0]) and characters[0] == characters[1]:
			stem = char_set(stem, 0, 'X').replace('X ', '')	
	if suffix == '':
		if 'consonant' in get_description(characters[-1]) and characters[-1] == characters[-2]:
			stem = char_set(stem, -1, 'X').replace(' X', '')	
	return ' - '.join([e for e in [prefix, stem, suffix] if e != ''])

def lose_glottal_stops(form):
	# Glottal stops aren't realised unless double or geminate
	characters = list(iter_chars(form))
	i = 0
	while i < (len(characters)):
		if characters[i] == 'ʔ': # glottal stop...
			if i == len(characters)-1 or characters[i+1] != 'ʔ': # ...not followed by another glottal stop
				form = char_set(form, i, 'X')
			i += 1 # if it's a double glottal stop, leave the second one alone
		i += 1
	form = form.replace(' X', '')
	form = form.replace('X ', '')
	# Remove any leading or trailing morphological separators
	if form[:2] == '- ': form = form[2:]
	if form[-2:] == ' -': form = form[:-2]
	return form

def resolve_hiatus(form):
	# VʾV > VV (analogically) in forms with stem-initial glottal stop
	prefix, stem, suffix = segment(form)
	if prefix == '': return form
	characters_stem = list(iter_chars(stem))
	characters_prefix = list(iter_chars(prefix))
	if characters_stem[0] == 'ʔ' and 'vowel' in get_description(characters_stem[1]) and 'vowel' in get_description(characters_prefix[-1]):
		stem = char_set(stem, 0, 'X').replace('X ', '')
	return ' - '.join([e for e in [prefix, stem, suffix] if e != ''])

def eyin_to_eyn(form):
	# the suffix -in appears as -n after stem-final ey
	return form.replace('ɛ j - i: n', 'ɛ j - n')

def a_contraction(form):
	# āa > ā
	characters = list(iter_chars(form))
	for i in range(len(characters)-1):
		if characters[i] == 'a:' and characters[i+1] == 'a':
			form = char_set(form, i+1, 'X')
	return form.replace(' X', '')

"""
Generating individual levels of analysis
"""

def generate_preform(lexeme, cell):
	rows = []
	forms = [get_stem(lexeme, cell)]
	comment = ''
	# If I-n peal imperative, get rid of first vowel. I.e. essentially encoding as a different stem, but we don't have a way of specifying morphophonological conditions in stem selection.
	if 'imp.' in cell and binyan(lexeme) == 'peal' and inflection_class(lexeme) == 'sound' and radicals(lexeme)[0] == 'n': # special vowel reduction in peal imperative so that n-assimilation will be able to apply in I-n verbs.
		forms = ['n ' + f[4:] for f in forms] # delete first vowel
		comment = "I-n verbs do not have reflexes of vowel deletion between first and second radicals"
	# If it's a nominal form: get nominal affixes
	if not set(properties(cell)).isdisjoint(set(['ptcp','inf','ipfv'])):
		nom_affixes = get_affixes(cell, nominal_affixes)
		forms = sum([create_forms(lexeme, stem, nom_affixes) for stem in forms], [])
	# If it's a finite form: get verbal affixes
	if set(properties(cell)).isdisjoint(set(['ptcp','inf'])):
		vb_affixes = get_affixes(cell)
		forms = sum([create_forms(lexeme, stem, vb_affixes) for stem in forms], [])		
	# Create preform row for table
	overabundance_tag = 'alternative form' if len(forms) > 1 else ''
	for i in range(len(forms)):
		form = forms[i]
		orth_form = form.replace(' ','')		
		row = {
			'lexeme': lexeme,
			'cell': cell,
			'orth_form': orth_form.replace('-', ''),
			'analysed_orth_form': orth_form,
			'phon_form': transliterate_to_IPA(form.replace(' - ', ' ')),
			'analysed_phon_form': transliterate_to_IPA(form),
			'analysis_tag' : 'abstract form',
			'overabundance_tag': overabundance_tag,
			'comment':comment,
			'source':'thackston1999introduction',
			'POS':'verb'
			}
		rows.append(row)
	return rows

def generate_morph_form(preform_row):
	preform = preform_row['analysed_phon_form']
	comment = []
	# Apply diachronic rules	
	contracted_form = vowel_glide_contraction(preform)
	if contracted_form != preform: comment.append("Historical contraction of vowel-glide-vowel sequence")
	spirantised_form = spirantisation(contracted_form) # Apply spirantisation
	if spirantised_form != contracted_form: comment.append("Historical spirantisation")
	assimilated_form = n_assimilation(spirantised_form)
	if assimilated_form != spirantised_form: comment.append("n-assimilation")	
	hiatus_resolved = resolve_hiatus(assimilated_form)
	if hiatus_resolved != assimilated_form: comment.append("Stem-initial intervocalic glottal stop deleted analogically")
	raised_form = ey_raising(hiatus_resolved)
	if raised_form != hiatus_resolved: comment.append("Historical raising of ɛj > i:j syllable finally")
	ey_in_contracted = eyin_to_eyn(raised_form)
	if ey_in_contracted != raised_form: comment.append('Suffix -i:n reduced to -n after stem-final ɛj')	
	# Environments for blocking syllabic ālap from vowel reduction
	if inflection_class(preform_row['lexeme']) == 'II-weak' and binyan(preform_row['lexeme']) == 'afel' and segment(ey_in_contracted)[0] == '': # Block reduction to syllabic glottal stop in unprefixed forms of afel hollow verbs
		block_syllabic_alap = True
	elif inflection_class(preform_row['lexeme']) == 'I-ālap' and binyan(preform_row['lexeme']) == 'peal' and ('imp.' in preform_row['cell'] or 'ptcp.pass.' in preform_row['cell']): # also block reduction to syllabic glottal stop in imperative and passive participles of I-ālap peal verbs
		block_syllabic_alap = True
	else: block_syllabic_alap = False
	# Applying vowel reduction (to stem if optional suffix, else the whole form)
	if preform_row['cell'] in ( # If optional suffix -un or -ēn, vowel reduction is applied to the stem only
			'pst.pfv.ind.3.masc.pl',
			'pst.pfv.ind.3.fem.pl',
			'imp.2.masc.pl',
			'imp.2.fem.pl',
			'ipfv.ind.2.masc.sg'): # suffix -att also doesn't affect vowel reduction
		try: stem, suffix = ey_in_contracted.split(' - ')
		except ValueError: stem, suffix = ey_in_contracted, None # No suffix
		reduced_form = vowel_reduction(stem, block_syllabic_alap = block_syllabic_alap)
		if suffix: reduced_form += (' - ' + suffix)			
	else: reduced_form = vowel_reduction(ey_in_contracted, block_syllabic_alap = block_syllabic_alap) # Apply vowel deletion to the whole form
	if reduced_form != ey_in_contracted: comment.append("Vocalic reduction")
	third_radical = radicals(preform_row['lexeme'])[2]
	if third_radical in ('h','ħ', 'r', 'ʕ', 'ʔ'): # Checking if 3rd radical is a guttural consonant
		vowel_lowered = lowering_before_gutturals(reduced_form, third_radical)
	else: vowel_lowered = reduced_form
	if vowel_lowered != reduced_form: comment.append('ɛ > a before gutturals in guttural stems')	
	# Create row	
	morph_form = vowel_lowered
	orth_form = transliterate_from_IPA(morph_form).replace(' ', '')
	morph_row = preform_row.copy()
	morph_row['orth_form'] = orth_form.replace('-', '')
	morph_row['analysed_orth_form'] = orth_form
	morph_row['phon_form'] = morph_form.replace(' - ', ' ')
	morph_row['analysed_phon_form'] = morph_form
	morph_row['analysis_tag'] = 'morphological form'
	morph_row['comment'] = ", ".join(comment)
	return morph_row

def generate_phonological_form(morph_row):
	morph_form = morph_row['analysed_phon_form']
	comment = []
	# Apply morphophonological rules (metathesis)
	lexeme = morph_row['lexeme']
	if not ('ethpeel' in lexeme or 'ethpaal' in lexeme): # Don't bother metathesising other binyanim
		metathesised_form = morph_form
	else:
		metathesised_form = metathesis(morph_form)
		if metathesised_form != morph_form: comment.append("Metathesis")
	# Apply gemination (cc > c:)
	if ('pael' in lexeme or 'ethpaal' in lexeme): # Only applies to geminate templates
		geminated_form = gemination(metathesised_form)
		if geminated_form != metathesised_form: comment.append('Double consonants interpreted as long consonants in geminate templates')
	else: geminated_form = metathesised_form
	# Apply degemination (double consonants at word boundaries become single within stems)
	degeminated_form = degemination(geminated_form)
	if degeminated_form != geminated_form: comment.append("Double consonants within stems become single at word boundaries")
	# Finished derivation	
	phonological_form = degeminated_form
	orth_form = transliterate_from_IPA(phonological_form).replace(' ', '')
	# Create row
	phonological_row = morph_row.copy()
	phonological_row['orth_form'] = orth_form.replace('-', '')
	phonological_row['analysed_orth_form'] = orth_form
	phonological_row['phon_form'] = phonological_form.replace(' - ', ' ')
	phonological_row['analysed_phon_form'] = phonological_form
	phonological_row['analysis_tag'] = 'phonological form'
	phonological_row['comment'] = ", ".join(comment)
	return phonological_row	


		
def generate_phonetic_form(phonological_row):
	phonological_form = phonological_row['analysed_phon_form']
	comment = []
	# Apply phonetic rules
	prosthesised_form = prosthesis(phonological_form)
	if prosthesised_form != phonological_form: comment.append("Prosthesis (vocalisation of y, w, ʔ)")
	spirantised_form = spirantisation(prosthesised_form)
	if spirantised_form != prosthesised_form: comment.append("Synchronic spirantisation")
	delete_final_j = glide_deletion(spirantised_form)
	if delete_final_j != spirantised_form: comment.append('Word-final j not realised after i:')
	glottal_stops_deleted = lose_glottal_stops(delete_final_j)
	if glottal_stops_deleted != delete_final_j: comment.append('Glottal stops are not realised unless double/geminate')
	a_contracted = a_contraction(glottal_stops_deleted)
	if a_contracted != glottal_stops_deleted: comment.append('a:a contracts to ā')
	phonetic_form = a_contracted
	orth_form = transliterate_from_IPA(phonetic_form).replace(' ', '')
	# Create row
	phonetic_row = phonological_row.copy()
	phonetic_row['orth_form'] = orth_form.replace('-', '')
	phonetic_row['analysed_orth_form'] = orth_form
	phonetic_row['phon_form'] = phonetic_form.replace(' - ', ' ')
	phonetic_row['analysed_phon_form'] = phonetic_form
	phonetic_row['analysis_tag'] = 'phonetic form'
	phonetic_row['comment'] = ", ".join(comment)
	return phonetic_row

"""
Generate forms table
"""

def create_forms_table():
	for_forms_table = []
	cells = list(pd.read_csv(path + "cells.csv")['cell_id']) # Read cells	
	total = len(lexemes)
	counter = 0
	for lexeme in lexemes.index:
		counter += 1
		print("Generating paradigm for %s (%s/%s)" % (lexeme, counter, total))
		paradigm = []
		for cell in cells:
			if binyan(lexeme) in ('ethpeel','ethpaal','ettafal') and 'pass' in properties(cell): continue # eth- binyanim do not have passive participles
			rows = generate_preform(lexeme, cell)
			for preform_row in rows.copy():
				# Apply diachronic rules to generate morphological form
				morph_row = generate_morph_form(preform_row) 
				rows.append(morph_row)
				# Apply morphophonological rules to generate phonological form
				phonological_row = generate_phonological_form(morph_row)
				rows.append(phonological_row)
				# Apply phonological rules to generate phonetic form
				phonetic_row = generate_phonetic_form(phonological_row)
				rows.append(phonetic_row)
			paradigm += rows # Add to this lexeme's paradigm
		paradigm = pd.DataFrame(paradigm)
		paradigm = paradigm.sort_values( # Make sure order is correct
			by=["cell", "analysis_tag"],
			key=lambda col: [cells.index(x) if col.name == "cell" else ['abstract form', 'morphological form', 'phonological form', 'phonetic form'].index(x) for x in col]
		)		
		for_forms_table.append(paradigm)
	forms_table = pd.concat(for_forms_table) # Add together to big dataframe
	forms_table.insert(0, "form_id", [f"f{i+1}" for i in range(len(forms_table))]) # Add form_id column
	forms_table.to_csv(path + "forms.csv", index=False) # Write to csv
		
def main():
	"""
	Generate the full forms table and write it to 'forms.csv'.
	"""
	create_forms_table()

if __name__ == "__main__":
	main()
