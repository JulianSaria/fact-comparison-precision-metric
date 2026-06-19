# define special rules for specific keys in the factset
special_keys = [
    "duration",
    "description",
    "uploadDate",
    "@type"
]

# Define a mapping of nearby characters for each key on the keyboard
keyboard_mapping = {
    'q': 'was',
    'w': 'qase',
    'e': 'wsdr',
    'r': 'edft',
    't': 'rfgy',
    'y': 'tghu',
    'u': 'yhji',
    'i': 'ujko',
    'o': 'iklp',
    'p': 'ol',
    'a': 'qwsxz',
    's': 'qwedcxza',
    'd': 'wersfvxc',
    'f': 'ertdgvcx',
    'g': 'rtyfhvb',
    'h': 'tyugjbn',
    'j': 'yuihknm',
    'k': 'uiojlm',
    'l': 'iopk',
    'z': 'asx',
    'x': 'zsdc',
    'c': 'xdfv',
    'v': 'cfgb',
    'b': 'vghn',
    'n': 'bhjm',
    'm': 'njk',
}

# Define weights for different types of edits
# Weights for substitutions: 0.5 for likely typos, 1 otherwise
substitution_weights = {
    char1: {char2: 0.5 if char2 in keyboard_mapping.get(char1, '') else 1 for char2 in keyboard_mapping.get(char1, '')}
    for char1 in keyboard_mapping}