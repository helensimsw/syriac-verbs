# -*- coding: utf-8 -*-

"""
Generate paradigm cells for Classical Syriac verbs.
- both accurate morphosyntactic specifications and traditional labels
- conforming to unimorph specifications as far as possible.
"""

from itertools import product
import pandas as pd

path = 'paralex_data/'

features_values = pd.read_csv(path + 'features-values.csv')


def features_values_dict(dataframe):
	result = {}
	for i in range(len(dataframe)):
		row = dataframe.loc[i]
		feature, order, value = row.feature, row.canonical_order, row.value_id
		if feature not in result: result[feature] = [None,None]
		while len(result[feature]) < order: result[feature].append(None)
		result[feature][order-1] = value
	return result		
	
def all_combos(value_lists):
	# value_lists = contains one list per feature, containing all values to combine.
	combos = list(product(*value_lists))
	return ['.'.join([value for value in combo if value != None]) for combo in combos]
	
def generate_cells():
	"""
	Generate a list of all cells in the paradigm.
	"""
	tam_values = [
		'pst.pfv.ind', # = 'perfect'
		'fut.ind', # = 'imperfect'
		'ipfv.ind', # = 'present' (originally an inflected participle)
		'irr' # = irrealis value of the 'imperfect' (i.e. future)
		]
	features = features_values_dict(features_values)
	def generate_participles():
		values = [features['voice'], features['subject gender'], features['subject number']]
		combos = all_combos(values)
		return ['ptcp.' + combo for combo in combos]
	def generate_infinitives():
		return ['inf']
	def generate_finite_verbs():
		values = [tam_values, features['subject person'], features['subject gender'], features['subject number']]
		return all_combos(values)
	def generate_imperatives():
		values = [('2',), features['subject gender'], features['subject number']]
		combos = all_combos(values)
		return ['imp.' + combo for combo in combos]
	return generate_participles() + generate_infinitives() + generate_finite_verbs() + generate_imperatives()

def traditional_label(cell):
	"""
	Convert morphosyntactic specification to traditional Syriac terminology.
	"""
	# TAM
	cell = cell.replace('pst.pfv.ind', 'perfect')
	cell = cell.replace('fut.ind', 'imperfect')
	cell = cell.replace('irr', 'imperfect')
	cell = cell.replace('ipfv.ind', 'present')
	# Subject agreement
	if 'imp.' in cell and 'sg' in cell:
		for gender in ('masc.','fem.'): cell = cell.replace(gender, '') # Imperatives only mark gender in plural
	if '1' in cell and 'present' not in cell:
		for gender in ('masc.','fem.'): cell = cell.replace(gender, 'c.') # common gender
	if '2' in cell and 'sg' in cell and 'perfect' in cell and 'imperfect' not in cell:
		for gender in ('masc.','fem.'): cell = cell.replace(gender, 'c.') # 2sg doesn't mark gender in the perfect
	return cell
	
"""
Populating cells.csv with cell specifications
"""

cells = generate_cells()
df = pd.read_csv(path +'cells.csv')
df['cell_id'] = cells
df['traditional_label'] = [traditional_label(cell) for cell in cells]
df = df.set_index('cell_id')
df.to_csv(path + 'cells.csv')






