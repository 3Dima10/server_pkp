from flask import Flask, request, jsonify
from flask_cors import CORS
import json
from datetime import datetime
import os

app = Flask(__name__)
CORS(app) # Включаем CORS для всех доменов

# Создаем папку для сохранения данных, если её нет
DATA_FOLDER = "collected_data"
if not os.path.exists(DATA_FOLDER):
    os.makedirs(DATA_FOLDER)

@app.route('/collect', methods=['POST'])
def collect_data():
    try:
        # Получаем данные из запроса
        data = request.get_json()
        
        # Создаем имя файла на основе временной метки
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        json_filename = f"{DATA_FOLDER}/data_{timestamp}.json"
        
        # Сохраняем весь payload как json
        with open(json_filename, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        
        # Если прислано base64 содержимое js — декодируем и сохраняем .js файл
        file_saved = None
        if data and data.get('fileContentB64') and data.get('fileName'):
            try:
                import base64
                decoded = base64.b64decode(data['fileContentB64'])
                js_path = os.path.join(DATA_FOLDER, data['fileName'])
                with open(js_path, 'wb') as jf:
                    jf.write(decoded)
                file_saved = js_path
            except Exception as e:
                # не фатально — продолжаем
                print("JS save error:", e)

        return jsonify({
            "status": "success",
            "message": "Data received and saved",
            "json_filename": json_filename,
            "js_filename": file_saved
        }), 200
        
    except Exception as e:
        return jsonify({
            "status": "error",
            "message": str(e)
        }), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)