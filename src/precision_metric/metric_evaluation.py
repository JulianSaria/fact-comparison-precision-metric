from precision_metric.metrics import key_to_metrics, Metric
from precision_metric.helper_constants import special_keys
from precision_metric.helper_functions import prioritize_metric_on_key


# --------------------------------------------------------------------------------


def evaluate_metrics(token1, token2, entity, metrics, threshold):
    """
    Evaluate metrics between two tokens based on specified metric functions.

    Parameters:
    token1 (Token): First token object for comparison.
    token2 (Token): Second token object for comparison.
    entity (str): Entity identifier related to the tokens being compared.
    metrics (dict): Dictionary mapping metric names to their corresponding functions.
    threshold (float): Threshold value to determine if a metric value is significant.

    Returns:
    Metric or None: A `Metric` object if a metric value meets the threshold criteria, or None if no metric meets the threshold.
    """
    metric_values = []
    if token1.key in special_keys:
        metrics = prioritize_metric_on_key(token1.key)
    for metric in metrics:
        func = key_to_metrics[metric]
        metric_value = func(token1.value, token2.value)
        if metric_value == 0.0:
            metric_values.append(metric_value)
            break
        metric_values.append(metric_value)
    min_value = min(metric_values)
    if min_value <= threshold:
        used_metric = metrics[metric_values.index(min_value)]
        return Metric(used_metric, entity, token1.value, token2.value, min_value)
    return None


def compare_tokens_tokens(tokens1, tokens2, metrics, threshold, result=None):
    """
    Compare two lists of tokens and evaluate metrics for each token pair.

    Parameters:
    tokens1 (list): List of tokens from the first group.
    tokens2 (list): List of tokens from the second group.
    metrics (dict): Dictionary containing metric functions to be used for comparison.
    threshold (float): Threshold value to determine if a comparison metric is significant.
    result (list, optional): List to store the results of the metric evaluations. Defaults to None.

    Returns:
    list: A list of metrics that met the threshold criteria. If there are leftover tokens in either list, returns an empty list.
    """
    if result is None:
        result = []

    i = 0
    while i < len(tokens1):
        token1 = tokens1[i]
        j = 0
        while j < len(tokens2):
            token2 = tokens2[j]
            metric = evaluate_metrics(token1, token2, token1.key, metrics, threshold)
            if metric:
                result.append(metric)
                tokens1.pop(i)
                tokens2.pop(j)
                i -= 1  # Adjust index because we removed the current token1
                break   # Break the inner loop to stop checking current token1 with other token2
            j += 1
        i += 1
    if tokens1 and tokens2:
        return []
    return result


def compare_default_default(s1_grouped_by_key, s2_grouped_by_key, metrics, threshold):
    return compare_tokens_tokens(s1_grouped_by_key["default"], s2_grouped_by_key["default"], metrics, threshold)


def compare_default_dict(s1_grouped_by_key, s2_grouped_by_key, metrics, threshold):
    tokens2 = [value for sublist in s2_grouped_by_key.values() for value in sublist]
    return compare_tokens_tokens(s1_grouped_by_key["default"], tokens2, metrics, threshold)


def compare_dict_dict(s1_grouped_by_key, s2_grouped_by_key, metrics, threshold):
    metric_list = []
    for key in s1_grouped_by_key:
        if key in s2_grouped_by_key:
            metric = compare_tokens_tokens(s1_grouped_by_key[key], s2_grouped_by_key[key], metrics, threshold)
            if metric:
                metric_list.extend(metric)
            else:
                return []
    return metric_list


def determine_next_token_group(s1_tokens, s2_tokens, i, j, blacklist_i, blacklist_j, matched_i, matched_j):
    # If valid indices are provided, add them to the matched sets
    if i != -1 and j != -1:
        matched_i.add(i)
        matched_j.add(j)
    new_i = 0
    new_j = 0

    # Find the next available index for s1_tokens that is not in matched or blacklist
    while new_i in matched_i or new_i in blacklist_i:
        new_i += 1

    # Find the next available index for s2_tokens that is not in matched or blacklist
    while new_j in matched_j or new_j in blacklist_j:
        new_j += 1

    # If no valid group_id is found for s1_tokens, use the minimum blacklisted index
    if not any(token.group_id == new_i for token in s1_tokens):
        new_i = min(blacklist_i)

    # If no valid group_id is found for s2_tokens, use the minimum blacklisted index
    if not any(token.group_id == new_j for token in s2_tokens):
        new_j = min(blacklist_j)

    return new_i, new_j, blacklist_i, blacklist_j, matched_i, matched_j, 0


def update_indices(tokens, current_index, blacklist, matched, other_index, other_blacklist, other_matched, step, threshold, direction, is_i=True):
    """
    Update the current index by increasing or decreasing it, while ensuring it does not fall into blacklisted or matched indices.

    Parameters:
    tokens (list): List of tokens, each having a 'group_id' attribute.
    current_index (int): The current index to be updated.
    blacklist (set): Set of indices that are blacklisted for the current tokens.
    matched (set): Set of indices that are matched for the current tokens.
    other_index (int): The index for the other group of tokens (used for reference).
    other_blacklist (set): Set of indices that are blacklisted for the other group of tokens.
    other_matched (set): Set of indices that are matched for the other group of tokens.
    step (int): The current step in the iteration process.
    threshold (float): The threshold value used for comparison.
    direction (int): The direction to update the index, where 1 indicates an increment and -1 indicates a decrement.
    is_i (bool): Whether the current index is for the first group of tokens.

    Returns:
    tuple: A tuple containing the updated values for:
        - i (int): The updated index for the first group of tokens.
        - j (int): The updated index for the second group of tokens.
        - blacklist_i (set): The updated blacklist for the first group of tokens.
        - blacklist_j (set): The updated blacklist for the second group of tokens.
        - matched_i (set): The unchanged matched set for the first group of tokens.
        - matched_j (set): The unchanged matched set for the second group of tokens.
        - step (int): The updated step value.
        - threshold (float): The updated threshold value.
    """
    new_index = current_index + direction
    while new_index in blacklist or new_index in matched:
        new_index += direction

    if any(token.group_id == new_index for token in tokens):
        if is_i:
            return new_index, other_index, blacklist, other_blacklist, matched, other_matched, step, threshold
        else:
            return other_index, new_index, other_blacklist, blacklist, other_matched, matched, step, threshold
    else:
        other_blacklist.add(other_index)
        unique_group_ids = len(set(token.group_id for token in tokens))
        if len(blacklist) + len(matched) == unique_group_ids + len(matched):
            current_index = 0
            other_index = 0
            while current_index in matched:
                current_index += 1
            while other_index in other_matched:
                other_index += 1
            if is_i:
                return current_index, other_index, set(), set(), matched, other_matched, 0, threshold + 0.1
            else:
                return other_index, current_index, set(), set(), other_matched, matched, 0, threshold + 0.1
        else:
            step += 1
            if is_i:
                return current_index, other_index, blacklist, other_blacklist, matched, other_matched, step, threshold
            else:
                return other_index, current_index, other_blacklist, blacklist, other_matched, matched, step, threshold


def increase_j(s1_tokens, s2_tokens, i, j, blacklist_i, blacklist_j, matched_i, matched_j, step, threshold):
    return update_indices(s2_tokens, j, blacklist_j, matched_j, i, blacklist_i, matched_i, step, threshold, 1, is_i=False)


def increase_i(s1_tokens, s2_tokens, i, j, blacklist_i, blacklist_j, matched_i, matched_j, step, threshold):
    return update_indices(s1_tokens, i, blacklist_i, matched_i, j, blacklist_j, matched_j, step, threshold, 1, is_i=True)


def decrease_j(s1_tokens, s2_tokens, i, j, blacklist_i, blacklist_j, matched_i, matched_j, step, threshold):
    return update_indices(s2_tokens, j, blacklist_j, matched_j, i, blacklist_i, matched_i, step, threshold, -1, is_i=False)


def decrease_i(s1_tokens, s2_tokens, i, j, blacklist_i, blacklist_j, matched_i, matched_j, step, threshold):
    return update_indices(s1_tokens, i, blacklist_i, matched_i, j, blacklist_j, matched_j, step, threshold, -1, is_i=True)


def compare_groups(s1_tokens, s2_tokens, metrics, i=0, j=0, threshold=0.0, step=0, blacklist_i=None, blacklist_j=None,
                   matched_i=None, matched_j=None, list_metrics=None, verbose=False):
    """
      Compare groups of tokens from two lists based on specified metrics.

      This function recursively compares groups of tokens from two lists (s1_tokens and s2_tokens) based on various
      comparison metrics. It attempts to find matches between token groups and appends the results to a list of metrics.
      The function uses a step-based approach to navigate through the token groups and employs blacklists to avoid
      re-evaluating already compared groups.

      Parameters:
      s1_tokens (list): List of tokens from the first dataset.
      s2_tokens (list): List of tokens from the second dataset.
      metrics (list): List of comparison metrics to use (e.g., "levenshtein", "abbreviation").
      i (int, optional): Current group index in the first list (default is 0).
      j (int, optional): Current group index in the second list (default is 0).
      threshold (float, optional): Threshold value for comparison (default is 0.0).
      step (int, optional): Step counter for navigating through groups (default is 0).
      blacklist_i (set, optional): Set of blacklisted indices from the first list (default is None).
      blacklist_j (set, optional): Set of blacklisted indices from the second list (default is None).
      matched_i (set, optional): Set of matched indices from the first list (default is None).
      matched_j (set, optional): Set of matched indices from the second list (default is None).
      list_metrics (list, optional): List to store the comparison results (default is None).

      Returns:
      list: A list of comparison metrics containing the results of the comparisons.

      Steps Involved:
      1. Initialize default values for matched and blacklisted indices if not provided.
      2. Group tokens by their group_id from both lists.
      3. Group tokens within each group by their keys.
      4. Perform comparisons based on the presence of the "default" key in the grouped tokens.
      5. If a new metric is found:
          - Remove the tokens that belong to the current groups (i, j) from both lists.
          - Append the new metric to the list of metrics.
          - Determine the next token group indices.
      6. If no new metric is found, adjust the step and threshold values to explore other groups.
      7. Go to step 2 of the function until all tokens are compared or the threshold exceeds 1.1.
    """



    if matched_i is None:
        matched_i = set()
    if matched_j is None:
        matched_j = set()
    if blacklist_i is None:
        blacklist_i = set()
    if blacklist_j is None:
        blacklist_j = set()
    if list_metrics is None:
        list_metrics = []



    steps = {
        0: increase_j,
        1: increase_i,
        2: decrease_j,
        3: decrease_i
    }

    while s1_tokens and s2_tokens and threshold <= 1.1:
        step = step % 4

        s1_group = [token for token in s1_tokens if token.group_id == i]
        s2_group = [token for token in s2_tokens if token.group_id == j]

        if verbose:
            print("---------------------------------")
            print("I", i)
            print("J", j)
            print("Step", step)
            print("Threshold", threshold)
            print("blacklist_i", blacklist_i)
            print("blacklist_j", blacklist_j)
            print("matched_i", matched_i)
            print("matched_j", matched_j)
            print("Metrics", len(list_metrics))

        s1_grouped_by_key = {key: [token for token in s1_group if token.key == key] for key in
                             set(token.key for token in s1_group)}
        s2_grouped_by_key = {key: [token for token in s2_group if token.key == key] for key in
                             set(token.key for token in s2_group)}

        if "default" in s1_grouped_by_key.keys():
            if "default" in s2_grouped_by_key.keys():
                new_metric = compare_default_default(s1_grouped_by_key, s2_grouped_by_key, metrics, threshold)
            else:
                new_metric = compare_default_dict(s1_grouped_by_key, s2_grouped_by_key, metrics, threshold)
        else:
            if "default" in s2_grouped_by_key.keys():
                new_metric = compare_default_dict(s2_grouped_by_key, s1_grouped_by_key, metrics, threshold)
            else:
                new_metric = compare_dict_dict(s1_grouped_by_key, s2_grouped_by_key, metrics, threshold)

        if new_metric:
            for elem in reversed(s1_tokens):
                if elem.group_id == i:
                    s1_tokens.remove(elem)
            for elem in reversed(s2_tokens):
                if elem.group_id == j:
                    s2_tokens.remove(elem)
            list_metrics.append(new_metric)
            if s1_tokens and s2_tokens:
                (i, j, blacklist_i, blacklist_j, matched_i, matched_j, step) = determine_next_token_group(
                    s1_tokens, s2_tokens, i, j, blacklist_i, blacklist_j, matched_i, matched_j)
        else:
            (i, j, blacklist_i, blacklist_j, matched_i, matched_j, step, threshold) = steps[step](
                s1_tokens, s2_tokens, i, j, blacklist_i, blacklist_j, matched_i, matched_j, step, threshold)

    return list_metrics
