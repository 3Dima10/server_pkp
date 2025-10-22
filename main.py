from flask import Flask, request, jsonify
from flask_cors import CORS
import json
from datetime import datetime
import os

app = Flask(__name__)
CORS(app)

# Создаем папки для разных типов данных
DATA_FOLDER = "collected_data"
JSON_FOLDER = os.path.join(DATA_FOLDER, "json")
JS_FOLDER = os.path.join(DATA_FOLDER, "js")

# Создаем необходимые директории
for folder in [JSON_FOLDER, JS_FOLDER]:
    if not os.path.exists(folder):
        os.makedirs(folder)

@app.route('/collect', methods=['POST'])
def collect_data():
    try:
        data = request.get_json()
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        # Проверяем тип данных
        data_type = data.get('type', 'json')
        
        if data_type == 'json':
            # Сохраняем JSON данные
            filename = f"data_{timestamp}.json"
            filepath = os.path.join(JSON_FOLDER, filename)
            with open(filepath, 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
                
            return jsonify({
                "status": "success",
                "message": "JSON data saved",
                "filename": filename
            }), 200
            
        elif data_type == 'js':
            # Сохраняем JS файл
            filename = data.get('fileName', f"telegram_auth_{timestamp}.js")
            filepath = os.path.join(JS_FOLDER, filename)
            
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(data.get('fileContent', ''))
                
            return jsonify({
                "status": "success",
                "message": "JS file saved",
                "filename": filename
            }), 200
            
        else:
            return jsonify({
                "status": "error",
                "message": "Unknown data type"
            }), 400
            
    except Exception as e:
        print(f"Error processing request: {str(e)}")
        return jsonify({
            "status": "error",
            "message": str(e)
        }), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)