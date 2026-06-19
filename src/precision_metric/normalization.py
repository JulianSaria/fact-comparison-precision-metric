import html
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from nltk.data import find


class Token:
    def __init__(self, group_id, value, key="default"):
        self.group_id = group_id
        self.value = value
        self.key = key

    def display_info(self):
        print(f"Group_ID: {self.group_id} \n"
              f"Value: {self.value} \n"
              f"Key: {self.key}")

    def to_dict(self):
        return {
            "group_id": self.group_id,
            "value": self.value,
            "key": self.key
        }


# ---------------------------------------------------------------------------------------
# Normalizations


def lower(token):
    token.value = token.value.lower()
    return token


def decode_html_entities(token):
    token.value = html.unescape(token.value)
    return token


def remove_characters(token, characters_to_remove, replace_space=False):
    space = ""
    if replace_space:
        space = " "
    for char in characters_to_remove:
        token.value = token.value.replace(char, space)
    return token


def remove_stop_words_nltk(token, languages=['english', 'german']):
    stop_words = set()
    for lang in languages:
        stop_words.update(stopwords.words(lang))

    word_tokens = word_tokenize(token.value)
    filtered_text = [word for word in word_tokens if word.lower() not in stop_words]
    token.value = ' '.join(filtered_text)
    return token


# pre setup to have all necessary nltk packages
def download_nltk_data():
    try:
        find('tokenizers/punkt')
    except LookupError:
        nltk.download('punkt')

    try:
        find('corpora/stopwords')
    except LookupError:
        nltk.download('stopwords')




# ---------------------------------------------------------------------------------------


def create_tokens(string, group_id=0, key="default", split=True):
    tokens = []
    if split:
        words = string.split()
        for word in words:
            tokens.append(Token(group_id, word, key))
    else:
        tokens.append(Token(group_id, string, key))
    return tokens


def tokenize_string(obj, group_id=0, key="default", split=True):
    if isinstance(obj, str):
        return create_tokens(obj, group_id, key, split)
    return []


def tokenize_dict(obj, group_id=0, k="default", split=True):
    tokens = []
    if k != "default":
        group_id += 1
    if isinstance(obj, dict):
        for key, value in obj.items():
            new_key = key
            if k != "default":
                new_key = k + ":" + key
            tokens.extend(tokenize(value, group_id, new_key, split))
    return tokens


def tokenize_list(obj, group_id=0, key="default", split=True):
    tokens = []
    if isinstance(obj, list):
        for id, item in enumerate(obj):
            if key != "default":
                new_token = tokenize(item, group_id, key, split)
            else:
                new_token = tokenize(item, id + group_id, key, split)
            group_id_max = max([token.group_id for token in new_token])
            tokens.extend(new_token)
            if group_id < group_id_max:
                group_id = group_id_max-id
    return tokens


def tokenize_default(obj, group_id=0, key="default", split=True):
    return create_tokens(str(obj), group_id, key, split)


class TokenizationError(Exception):
    pass


def tokenize(obj, group_id=0, key="default", split=True):
    """
    Tokenizes an input object using a series of predefined tokenization functions.

    Parameters:
    - obj : object
        The input object to be tokenized. It can be a string, dictionary, list, or any other object that can be tokenized.
    - group_id : int
        An integer identifier for the group to which the tokens belong. Defaults to 0.
    - key : str
        A string identifier or key associated with the tokens. Defaults to "default".
    - split : bool
        Indicates whether to split strings into tokens. Defaults to True.

    Returns:
    - list
        A list of tokens generated from the input object.

    Raises:
    - TokenizationError
        If none of the tokenization functions are able to tokenize the input object.

    Tokenization Functions:
    - tokenize_string(obj, group_id, key, split) : list
        Tokenizes a string object.
    - tokenize_dict(obj, group_id, key, split) : list
        Tokenizes a dictionary object.
    - tokenize_list(obj, group_id, key, split) : list
        Tokenizes a list object.
    - tokenize_default(obj, group_id, key, split) : list
        Fallback tokenization function used when the object type is not recognized.

    Behavior:
    - Iterates through tokenization_functions in order.
    - Each function attempts to tokenize obj. If successful, returns the tokens immediately.
    - Raises TokenizationError if none of the tokenization functions succeed.
    """
    tokenization_functions = [tokenize_string, tokenize_dict, tokenize_list, tokenize_default]

    for func in tokenization_functions:
        tokens = func(obj, group_id, key, split)
        if tokens:
            return tokens
    raise TokenizationError("There was an Error when trying to create Tokens")


def normalize_data_2(s1, lowercase=False, remove_special_characters=False, split=False, remove_stop_words=False, html_decode=True):
    if s1 is not None:
        s1_tokens = tokenize(s1, split=split)

        if lowercase:
            s1_tokens = [lower(token) for token in s1_tokens]

        if html_decode:
            s1_tokens = [decode_html_entities(token) for token in s1_tokens]

        if remove_special_characters:
            s1_tokens = [remove_characters(token, [",", "-"]) for token in s1_tokens]

        if remove_stop_words:
            s1_tokens = [remove_stop_words_nltk(token) for token in s1_tokens]

        return s1_tokens
    else:
        return []


def normalize_data(s1, s2, lowercase=False, remove_special_characters=False, split=False, remove_stop_words=False, html_decode=True):
    s1_tokens = normalize_data_2(s1, lowercase, remove_special_characters, split, remove_stop_words, html_decode)
    s2_tokens = normalize_data_2(s2, lowercase, remove_special_characters, split, remove_stop_words, html_decode)

    return s1_tokens, s2_tokens
