from precision_metric.normalization import normalize_data, normalize_data_2
from precision_metric.metric_evaluation import compare_groups
from precision_metric.helper_functions import convert_to_dict
from precision_metric.metrics import evaluate_aggregate_rating


"""
Common Function Structure for Comparison Functions

Each function follows a similar structure involving normalization of input data,
comparison of the normalized data using specified metrics, and conversion of the results into a dictionary format.
Below is the template documentation for these functions.

Steps:
1. **Normalize Data:**
   The input strings `s1` and `s2` are normalized using the `normalize_data` function with customizable parameters.

   Args for `normalize_data`:
       s1 (str): The first input string.
       s2 (str): The second input string.
       lowercase (bool): If True, converts the strings to lowercase. Default is False.
       remove_special_characters (bool): If True, removes special characters from the strings. Default is False.
       split (bool): If True, splits the strings into tokens. Default is False.
       remove_stop_words (bool): If True, removes English and German stop words from the strings. Default is False.
       html_decode (bool): If True, decodes HTML entities in the strings. Default is True.

2. **Compare Groups:**
   The normalized data is compared using the `compare_groups` function with specified metrics.

   Args for `compare_groups`:
       normalized_s1 (str or list): The normalized first input string or list of tokens.
       normalized_s2 (str or list): The normalized second input string or list of tokens.
       metrics (list of str): A list of metric names to use for comparison.
                              Example metrics include "levenshtein", "abbreviation".

3. **Convert to Dictionary:**
   The results of the comparison are converted into a dictionary format using the `convert_to_dict` function.

   Args for `convert_to_dict`:
       name (str): The key for the top-level dictionary.
       metrics (list): A list of metric comparison results.
       tokens1 (list): A list of normalized tokens from the first input string.
       tokens2 (list): A list of normalized tokens from the second input string.
"""


def compare_name(s1, s2):
    normalized_s1, normalized_s2 = normalize_data(s1, s2, lowercase=True, remove_special_characters=True, split=True)
    metrics = compare_groups(normalized_s1, normalized_s2, metrics=["levenshtein", "abbreviation"])
    data = convert_to_dict("name", metrics, normalized_s1, normalized_s2)
    return data


def compare_director(s1, s2):
    normalized_s1, normalized_s2 = normalize_data(s1, s2, lowercase=True, remove_special_characters=True, split=True)
    metrics = compare_groups(normalized_s1, normalized_s2, metrics=["levenshtein", "abbreviation", "link"])
    data = convert_to_dict("director", metrics, normalized_s1, normalized_s2)
    return data


def compare_actor(s1, s2):
    normalized_s1, normalized_s2 = normalize_data(s1, s2, lowercase=True, remove_special_characters=True, split=True)
    metrics = compare_groups(normalized_s1, normalized_s2, metrics=["levenshtein", "abbreviation", "link"])
    data = convert_to_dict("actor", metrics, normalized_s1, normalized_s2)
    return data


def compare_creator(s1, s2):
    normalized_s1, normalized_s2 = normalize_data(s1, s2, lowercase=True, remove_special_characters=True, split=True)
    metrics = compare_groups(normalized_s1, normalized_s2, metrics=["levenshtein", "abbreviation", "link"])
    data = convert_to_dict("creator", metrics, normalized_s1, normalized_s2)
    return data


def compare_author(s1, s2):
    normalized_s1, normalized_s2 = normalize_data(s1, s2, lowercase=True, remove_special_characters=True, split=True)
    metrics = compare_groups(normalized_s1, normalized_s2, metrics=["levenshtein", "link"])
    return convert_to_dict("author", metrics, normalized_s1, normalized_s2)


def compare_duration(s1, s2):
    normalized_s1, normalized_s2 = normalize_data(s1, s2, lowercase=False, remove_special_characters=False)
    metrics = compare_groups(normalized_s1, normalized_s2, metrics=["duration"])
    data = convert_to_dict("duration", metrics, normalized_s1, normalized_s2)
    return data


def compare_genre(s1, s2):
    normalized_s1, normalized_s2 = normalize_data(s1, s2, lowercase=True, remove_special_characters=True)
    metrics = compare_groups(normalized_s1, normalized_s2, metrics=["levenshtein", "abbreviation"])
    data = convert_to_dict("genre", metrics, normalized_s1, normalized_s2)
    return data


def compare_music_by(s1, s2):
    normalized_s1, normalized_s2 = normalize_data(s1, s2, lowercase=True, remove_special_caracters=True, split=True)
    metrics = compare_groups(normalized_s1, normalized_s2, metrics=["levenshtein", "abbreviation", "link"])
    return convert_to_dict("music_by", metrics, normalized_s1, normalized_s2)


def compare_aggregate_rating(s1, s2):
    normalized_s1, normalized_s2 = normalize_data(s1, s2, lowercase=True, split=True)
    metrics = compare_groups(normalized_s1, normalized_s2, metrics=["aggregate"])
    aggregate_metric = evaluate_aggregate_rating(metrics)
    return convert_to_dict("aggregateRating", aggregate_metric, normalized_s1, normalized_s2)


def compare_trailer(s1, s2):
    normalized_s1, normalized_s2 = normalize_data(s1, s2, lowercase=False, remove_special_characters=False, split=False)
    metrics = compare_groups(normalized_s1, normalized_s2, metrics=["levenshtein", "abbreviation", "link"])
    data = convert_to_dict("trailer", metrics, normalized_s1, normalized_s2)
    return data


def compare_description(s1, s2):
    normalized_s1, normalized_s2 = normalize_data(s1, s2, lowercase=True, split=False, remove_stop_words=True)
    metrics = compare_groups(normalized_s1, normalized_s2, metrics=["description"])
    data = convert_to_dict("description", metrics, normalized_s1, normalized_s2)
    return data


def compare_context(s1, s2):
    normalized_s1, normalized_s2 = normalize_data(s1, s2, lowercase=False, split=False)
    metrics = compare_groups(normalized_s1, normalized_s2, metrics=["levenshtein", "link"])
    return convert_to_dict("context", metrics, normalized_s1, normalized_s2)


def compare_type(s1, s2):
    normalized_s1, normalized_s2 = normalize_data(s1, s2, lowercase=False, split=False)
    metrics = compare_groups(normalized_s1, normalized_s2, metrics=["levenshtein"])
    return convert_to_dict("type", metrics, normalized_s1, normalized_s2)


def compare_image(s1, s2):
    normalized_s1, normalized_s2 = normalize_data(s1, s2, lowercase=False, split=False)
    metrics = compare_groups(normalized_s1, normalized_s2, metrics=["link", "levenshtein"])
    return convert_to_dict("image", metrics, normalized_s1, normalized_s2)


def compare_url(s1, s2):
    normalized_s1, normalized_s2 = normalize_data(s1, s2, lowercase=False, split=False)
    metrics = compare_groups(normalized_s1, normalized_s2, metrics=["link"])
    return convert_to_dict("url", metrics, normalized_s1, normalized_s2)


def compare_keywords(s1, s2):
    normalized_s1, normalized_s2 = normalize_data(s1, s2, lowercase=True, remove_special_characters=True, split=True)
    metrics = compare_groups(normalized_s1, normalized_s2, metrics=["levenshtein", "abbreviation"])
    return convert_to_dict("keywords", metrics, normalized_s1, normalized_s2)


def compare_isbn(s1, s2):
    normalized_s1, normalized_s2 = normalize_data(s1, s2, lowercase=False, remove_special_characters=True, split=False, html_decode=False)
    metrics = compare_groups(normalized_s1, normalized_s2, metrics=["isbn"])
    return convert_to_dict("isbn", metrics, normalized_s1, normalized_s2)


def compare_publisher(s1, s2):
    normalized_s1, normalized_s2 = normalize_data(s1, s2, lowercase=True, remove_special_characters=True, split=False)
    metrics = compare_groups(normalized_s1, normalized_s2, metrics=["levenshtein", "link"])
    return convert_to_dict("publisher", metrics, normalized_s1, normalized_s2)


def compare_number_of_pages(s1, s2):
    normalized_s1, normalized_s2 = normalize_data(s1, s2, lowercase=False, remove_special_characters=False, split=False)
    metrics = compare_groups(normalized_s1, normalized_s2, metrics=["relative_difference"])
    return convert_to_dict("numberOfPages", metrics, normalized_s1, normalized_s2)


def compare_date_published(s1, s2):
    normalized_s1, normalized_s2 = normalize_data(s1, s2, lowercase=False, remove_special_characters=False, split=False)
    metrics = compare_groups(normalized_s1, normalized_s2, metrics=["date_difference"])
    return convert_to_dict("datePublished", metrics, normalized_s1, normalized_s2)


def compare_date_created(s1, s2):
    normalized_s1, normalized_s2 = normalize_data(s1, s2, lowercase=False, remove_special_characters=False, split=False)
    metrics = compare_groups(normalized_s1, normalized_s2, metrics=["date_difference"])
    return convert_to_dict("dateCreated", metrics, normalized_s1, normalized_s2)


def default_conversion(key, s1=None, s2=None):
    normalized_s1 = normalize_data_2(s1, lowercase=True, split=False)
    normalized_s2 = normalize_data_2(s2, lowercase=True, split=False)
    data = convert_to_dict(key, [], normalized_s1, normalized_s2)
    return data


# keys in the factset are mapped to their functions, for each key the specific function is called
key_to_function = {
    "@context": compare_context,
    "@type": compare_type,
    "name": compare_name,
    "director": compare_director,
    "actor": compare_actor,
    "creator": compare_creator,
    "author": compare_author,
    "publisher": compare_publisher,
    "image": compare_image,
    "duration": compare_duration,
    "description": compare_description,
    "genre": compare_genre,
    "url": compare_url,
    "musicBy": compare_music_by,
    "keywords": compare_keywords,
    "isbn": compare_isbn,
    "numberOfPage": compare_number_of_pages,
    "datePublished": compare_date_published,
    "dateCreated": compare_date_created,
    "aggregateRating": compare_aggregate_rating,
    "trailer": compare_trailer
}