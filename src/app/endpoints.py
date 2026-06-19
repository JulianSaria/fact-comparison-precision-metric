import json
from precision_metric.helper_functions import normalize_key
from flask import request, render_template, jsonify, Blueprint
from precision_metric.transformations import process_data, transform_pandas_to_html_template

main = Blueprint('endpoints', __name__)

@main.route('/')
def index():
    return render_template('index.html')


@main.route('/upload', methods=['POST'])
def upload_files():
    """
    Handle the file upload and comparison process.

    Returns:
    - JSON response with an error message if files are missing or invalid.
    - JSON response with compared facts if 'Accept' header is 'application/json'.
    - HTML response with a rendered template if 'Accept' header is not 'application/json'.
    """
    if 'file1' not in request.files or 'file2' not in request.files:
        return jsonify({"error": "Please upload both files"}), 400

    file1 = request.files['file1']
    file2 = request.files['file2']
    print("IT EXISTS")

    # Check file extensions
    if not (file1.filename.endswith('.json') and file2.filename.endswith('.json')):
        return jsonify({"error": "Both files must have a .json extension"}), 400

    # Check MIME types
    print(file1.content_type)
    if not (file1.content_type == 'application/json' and file2.content_type == 'application/json'):
        return jsonify({"error": "Both files must be JSON files"}), 400

    try:
        data1 = json.loads(file1.read().decode('utf-8'))
        data2 = json.loads(file2.read().decode('utf-8'))

        # normalizes every key of the json input to the singular form
        data1 = {normalize_key(key): value for key, value in data1.items()}
        data2 = {normalize_key(key): value for key, value in data2.items()}

        json_data, pandas_data, not_compared_keys = process_data(data1, data2)

    except Exception as e:
        return jsonify({"error": str(e)}), 400
    if request.headers.get('Accept') == 'application/json':
        return jsonify(json_data)
    else:
        return render_template('result.html', table=transform_pandas_to_html_template(pandas_data),
                               keys=not_compared_keys)
