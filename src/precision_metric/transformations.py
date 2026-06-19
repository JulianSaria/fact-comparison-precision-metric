import pandas as pd
from bs4 import BeautifulSoup
from precision_metric.comparision_functions import default_conversion, key_to_function
from precision_metric.helper_functions import color_cells, truncate_text


def format_to_pandas_df(json_dic):
    """
    Transforms a nested JSON-like dictionary structure into a formatted pandas DataFrame.

    Args:
        json_dic (dict): A dictionary where the key is a name (string) and the value is another dictionary
                     containing 'metrics', 'local_leftover_facts', and 'remote_leftover_facts'.

    Returns:
        pandas.DataFrame: A DataFrame with the extracted and transformed json_dic, indexed by the names.
    """
    formatted_data = []

    for name, content in json_dic.items():
        for metrics in content['metrics']:
            for metric in metrics:
                formatted_data.append({
                    'Entity': metric['entity'],
                    'Data1': metric['value_1'],
                    'Data2': metric['value_2'],
                    'Metric': metric['metric'],
                    'value': metric['value_metric']
                })
        for token1 in content['local_leftover_facts']:
            formatted_data.append({
                'Entity': token1['key'],
                'Data1':  token1['value'],
                'Data2':  "---",
                'Metric': "---",
                'value':  "---"
            })
        for token2 in content['remote_leftover_facts']:
            formatted_data.append({
                'Entity': token2['key'],
                'Data1':  "---",
                'Data2':  token2['value'],
                'Metric': "---",
                'value':  "---"
            })

    df = pd.DataFrame(formatted_data)

    # Set the index to the name variable for every row
    df.index = [name] * len(df)
    return df


def transform_pandas_to_html_template(combined_df):
    """
    Transform a pandas DataFrame into an HTML table with customized formatting.

    Parameters:
    - combined_df (pd.DataFrame): The pandas DataFrame to be transformed.

    Returns:
    - html_table (str): The transformed HTML table as a string with custom formatting.
    """

    combined_df['value'] = pd.to_numeric(combined_df['value'], errors='coerce')
    combined_df['value'] = combined_df['value'].round(3)

    # Calculate the average, ignoring NaN values
    average_value = combined_df['value'].mean(skipna=True)

    combined_df.loc['AVG'] = [''] * len(combined_df.columns)
    combined_df.loc['AVG', 'value'] = average_value

    combined_df = combined_df.map(lambda x: truncate_text(x, limit=80))

    html_table = combined_df.to_html(classes='data', header=True, escape=False)

    soup = BeautifulSoup(html_table, 'html.parser')

    # colors the table according to the value inside the table entry
    for tr in soup.find_all('tr'):
        for i, td in enumerate(tr.find_all('td')):
            val = None
            if td.get_text() == "---":
                val = td.get_text()
            if (i + 1) % 5 == 0:
                val = td.get_text()
            class_name = 'value' + "-" + color_cells(val)
            td['class'] = class_name

    # Convert the modified HTML back to a string
    modified_html_table = str(soup)
    html_table = modified_html_table
    return html_table


def process_data(data1, data2):
    """
        Process and compare two dictionaries of data.

        This function takes two dictionaries of data, `data1` and `data2`, and performs the following steps:
        1. Compare the data for matching keys using predefined comparison functions.
        2. Convert the comparison results into a json Format and a pandas DataFrame.
        3. Identify and process keys that do not have corresponding comparison functions or data in the other dictionaries.
        4. Return the combined results as a dictionary (JSON) and a pandas DataFrame.

        Parameters:
        - data1 (dict): The first dictionary of data to compare.
        - data2 (dict): The second dictionary of data to compare.

        Returns:
        - compared_facts_dict (dict): A dictionary containing the comparison results and missing facts.
        - combined_df (pd.DataFrame): A pandas DataFrame containing all comparison results.
        - not_compared_keys (list): A list of keys that exist in both dictionaries but do not have corresponding comparison functions.

        The returned dictionary, `compared_facts_dict`, includes:
        - compared_facts: Comparison results for keys with corresponding functions.
        - local_missing_facts: Facts present in `data2` but missing in `data1`.
        - remote_missing_facts: Facts present in `data1` but missing in `data2`.
        - not_compared_facts: Facts present in both dictionaries but without comparison functions.
    """
    dataframes = []
    dataframes_missing = []
    not_compared_keys = []
    json_compared_facts = {}
    remote_missing_facts = {}
    not_compared_facts = {}
    local_missing_facts = {}

    for key, value in data1.items():
        # Call the function corresponding to the key if it exists
        if key in key_to_function:
            if key in data2:
                data = key_to_function[key](value, data2[key])
                json_compared_facts.update(data)
                df = format_to_pandas_df(data)
                dataframes.append(df)
            else:
                # key_to_function exist but nothing to compare
                data = default_conversion(key, s1=value)
                remote_missing_facts.update(data)
                df = format_to_pandas_df(data)
                dataframes_missing.append(df)
        else:
            if key in data2:
                # key_to_function does not exist even though something can be compared
                not_compared_keys.append(key)
                facts_1 = default_conversion(key, s1=value, s2=data2[key])
                not_compared_facts.update(facts_1)
            else:
                # key_to_function does not exist but there is also nothing to compare
                data = default_conversion(key, s1=value)
                remote_missing_facts.update(data)
                df = format_to_pandas_df(data)
                dataframes_missing.append(df)
    for key, value in data2.items():
        if key not in data1:
            data = default_conversion(key, s2=value)
            local_missing_facts.update(data)
            df = format_to_pandas_df(data)
            dataframes_missing.append(df)

    compared_facts_dict = {"compared_facts": json_compared_facts}
    local_missing_dict = {"local_missing_facts": local_missing_facts}
    remote_missing_dict = {"remote_missing_facts": remote_missing_facts}
    not_compared_dict = {"not_compared_facts": not_compared_facts}
    compared_facts_dict = {**compared_facts_dict, **local_missing_dict, **remote_missing_dict, **not_compared_dict}

    dataframes.extend(dataframes_missing)
    combined_df = pd.concat(dataframes)

    return compared_facts_dict, combined_df, not_compared_keys
