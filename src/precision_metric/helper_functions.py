from datetime import timedelta
from dateutil import parser
import re


# depending on the key only specific metrics are allowed to be used
def prioritize_metric_on_key(key):
    if key == "duration":
        return ["duration"]
    if key == "description":
        return ["description"]
    if key == "uploadDate":
        return ["date_difference"]
    if key == "@type":
        return ["perfect_match"]
    else:
        return ["levenshtein"]


def convert_to_float(s):
    try:
        # Replace the comma with a dot
        s = s.replace(',', '.')
        # Convert the string to a float
        return float(s)
    except ValueError as e:
        print(f"Error: {e}")
        return s


def calculate_time(time_string):

    # Use regular expressions to extract the hour and minute components
    hour_match = re.search(r'(\d+)[Hh]', time_string)
    minute_match = re.search(r'(\d+)[Mm]', time_string)
    second_match = re.search(r'(\d+)[Ss]', time_string)
    # Extract hours, minutes and seconds if matches are found
    hours = int(hour_match.group(1)) if hour_match else 0
    minutes = int(minute_match.group(1)) if minute_match else 0
    seconds = int(second_match.group(1)) if second_match else 0

    time_delta = timedelta(hours=hours, minutes=minutes, seconds=seconds)

    return time_delta


def get_date(date_string):
    try:
        date1 = parser.parse(date_string)
        date1_naive = date1.replace(tzinfo=None)
        return date1_naive
    except Exception as e:
        print(f"An error occurred: {e}")
        return None


def color_cells(value):
    if value is None:
        return "default"
    if value == "NaN" or value == "---":
        color = 'lightred'
    else:
        value = float(value)
        if value == 0.0:
            color = 'green'
        elif value < 0.5:
            color = 'yellow'
        else:
            color = 'red'
    return color


def normalize_key(key):
    # Simple heuristic to convert plural to singular
    if key.endswith('s'):
        return key[:-1]
    return key


def truncate_text(text, limit=40):
    if isinstance(text, str):
        return text if len(text) <= limit else text[:limit] + '...'
    return text


def convert_to_dict(name, metrics, tokens1, tokens2):
    """
       Converts input data into a nested dictionary structure with specified format.

       Args:
           name (str): The name to be used as the key for the top-level dictionary.
           metrics (list of lists): A list of lists, where each inner list contains metric objects that
                                    have a `to_dict` method to convert them into dictionaries.
           tokens1 (list): A list of token objects that have a `to_dict` method to convert them into dictionaries.
           tokens2 (list): A list of token objects that have a `to_dict` method to convert them into dictionaries.

       Returns:
           json_dict: A dictionary combined of all the Args
    """
    metrics_dicts = [[metric.to_dict() for metric in metric_list] for metric_list in metrics]
    tokens1_dicts = [token.to_dict() for token in tokens1]
    tokens2_dicts = [token.to_dict() for token in tokens2]

    json_dict = {
        name: {
            "metrics": metrics_dicts,
            "local_leftover_facts": tokens1_dicts,
            "remote_leftover_facts": tokens2_dicts
        }
    }
    return json_dict




