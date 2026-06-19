import numpy as np
from precision_metric.helper_constants import substitution_weights
from precision_metric.helper_functions import calculate_time, get_date, convert_to_float

# ---------------------------------------------------------------------------------------
# Metrics


class Metric:
    def __init__(self, metric, entity, value_1, value_2, value_metric):
        self.metric = metric
        self.entity = entity
        self.value_1 = value_1
        self.value_2 = value_2
        self.value_metric = value_metric

    def display_info(self):
        print(f"Metric: {self.metric} \n"
              f"Entity: {self.entity} \n"
              f"Compared Values: {self.value_1} | {self.value_2} \n"
              f"Metric Measure: {self.value_metric}")

    def to_dict(self):
        return {
            "metric": self.metric,
            "entity": self.entity,
            "value_1": self.value_1,
            "value_2": self.value_2,
            "value_metric": self.value_metric
        }

# looks if a word is a subset of another word
def abbreviation(word1, word2):
    word1_lower = word1.lower()
    word2_lower = word2.lower()
    if set(word1_lower).issubset(set(word2_lower)):
        return 0.0
    if set(word2_lower).issubset(set(word1_lower)):
        return 0.0
    return 1.0


def link(word1, word2):
    if word1.startswith(("https:", "http:")) and word2.startswith(("https:", "http:")):
        return 0.0
    return 1.0


def perfect_match(word1, word2):
    if word1 == word2:
        return 0.0
    return 2.0


# takes into account key typos and normalizes the levenshtein distance
def weighted_levenshtein_distance(word1, word2):
    # Calculate the Levenshtein distance with weighted costs for substitutions
    distance_matrix = np.zeros((len(word1) + 1, len(word2) + 1))
    for i in range(len(word1) + 1):
        distance_matrix[i][0] = i
    for j in range(len(word2) + 1):
        distance_matrix[0][j] = j
    for i in range(1, len(word1) + 1):
        for j in range(1, len(word2) + 1):
            cost = 0 if word1[i - 1] == word2[j - 1] else substitution_weights.get(word1[i - 1], {}).get(word2[j - 1], 1)
            distance_matrix[i][j] = min(distance_matrix[i - 1][j] + 1, distance_matrix[i][j - 1] + 1,
                                        distance_matrix[i - 1][j - 1] + cost)
    return distance_matrix[-1][-1] / max(len(word1), len(word2))


# relative time difference between two time frames, time can be only parsed if in a valid format (H, M, S exist)
def duration(word1, word2):
    t1 = calculate_time(word1)
    t2 = calculate_time(word2)
    delta = abs(t1 - t2)
    max_time = max(t1, t2)

    return delta/max_time


# checks how many words match in both sets
def description(word1, word2):
    words1 = set(word1.lower().split())
    words2 = set(word2.lower().split())

    # Find common words
    common_words = words1.intersection(words2)

    # Calculate total unique words in both texts
    total_unique_words = words1.union(words2)

    # Calculate similarity ratio
    similarity_ratio = len(common_words) / len(total_unique_words)

    return 1 - similarity_ratio


def isbn(word1, word2):
    if word1 == word2:
        return 0.0
    return 1.0


def aggregate(word1, word2):
    return 0.0


# works only if the best-, worstRating and ratingValue is defined, otherwise returns NaN
def evaluate_aggregate_rating(metrics):
    worst_rating = []
    best_rating = []
    rating_value = []
    for metric in metrics:
        for m in metric:
            if m.entity == "bestRating":
                best_rating.append(convert_to_float(m.value_1))
                best_rating.append(convert_to_float(m.value_2))
            if m.entity == "worstRating":
                worst_rating.append(convert_to_float(m.value_1))
                worst_rating.append(convert_to_float(m.value_2))
            if m.entity == "ratingValue":
                rating_value.append(convert_to_float(m.value_1))
                rating_value.append(convert_to_float(m.value_2))
    if len(worst_rating) == 2 and len(best_rating) == 2 and len(rating_value) == 2:
        rating_a = rating_value[0] / (best_rating[0] - worst_rating[0])
        rating_b = rating_value[1] / (best_rating[1] - worst_rating[1])
        diff = abs(float(rating_a)-float(rating_b))
        return [[Metric("ratingDifference", "aggregateRating", rating_a, rating_b, diff)]]
    else:
        return [[Metric("ratingDifference", "aggregateRating", "NaN", "NaN", 1.0)]]


# calculates the relate date distance, distances higher than 5 years are set to 1.0
def date_difference(word1, word2):
    # adjust the metric max_day range if needed
    max_days = 365 * 5
    date1 = get_date(word1)
    date2 = get_date(word2)
    difference = abs(date1 - date2)
    difference_in_days = difference.days + difference.seconds / (24 * 3600)

    # Normalize the difference to a value between 0 and 1
    normalized_difference = min(difference_in_days / max_days, 1.0)

    return normalized_difference


# calculates the relative page difference of books
def relative_difference(word1, word2):
    numb1 = float(word1)
    numb2 = float(word2)
    diff = abs(numb1 - numb2)
    max_numb = max(numb1, numb2)
    return diff/max_numb


key_to_metrics = {
    "levenshtein": weighted_levenshtein_distance,
    "abbreviation": abbreviation,
    "link": link,
    "duration": duration,
    "description": description,
    "isbn": isbn,
    "aggregate": aggregate,
    "relative_difference": relative_difference,
    "date_difference": date_difference,
    "perfect_match": perfect_match
}