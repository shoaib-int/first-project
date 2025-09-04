from flask import Flask, request, jsonify
import os
import pandas as pd
import numpy as np

app = Flask(__name__)
UPLOAD_FOLDER = 'uploaded_files'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route('/upload', methods=['POST'])
def upload_file():
    file = request.files['file']
    if file.filename.endswith('.csv'):
        filepath = os.path.join(UPLOAD_FOLDER, file.filename)
        file.save(filepath)

        # Load and analyze CSV
        df = pd.read_csv(filepath)
        summary = {
            'columns': df.columns.tolist(),
            'shape': df.shape,
            'missing_values': df.isnull().sum().to_dict(),
            'mean': df.select_dtypes(include=[np.number]).mean().to_dict(),
            'median': df.select_dtypes(include=[np.number]).median().to_dict(),
        }
        return jsonify({'status': 'success', 'summary': summary})
    return jsonify({'status': 'error', 'message': 'Please upload a CSV file.'})

if __name__ == '__main__':
    app.run(debug=True)
