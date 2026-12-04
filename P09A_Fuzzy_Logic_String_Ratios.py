"""Required packages: fuzzywuzzy, python-Levenshtein (optional speed-up). Install with: python -m pip install fuzzywuzzy python-Levenshtein"""

from fuzzywuzzy import fuzz, process

first_text = "I love fuzzysforfuzzys"
second_text = "I am loving fuzzysforfuzzys"

print("FuzzyWuzzy Ratio:", fuzz.ratio(first_text, second_text))
print("FuzzyWuzzy Partial Ratio:", fuzz.partial_ratio(first_text, second_text))
print("FuzzyWuzzy Token Sort Ratio:", fuzz.token_sort_ratio(first_text, second_text))
print("FuzzyWuzzy Token Set Ratio:", fuzz.token_set_ratio(first_text, second_text))
print("FuzzyWuzzy WRatio:", fuzz.WRatio(first_text, second_text))

query = "fuzzys for fuzzys"
choices = ["fuzzy for fuzzy", "fuzzy fuzzy", "g. for fuzzys"]
print("List of ratios:", process.extract(query, choices))
print("Best match:", process.extractOne(query, choices))

"""Description: Calculates several fuzzy string similarity ratios and finds the closest matching text from a list."""
