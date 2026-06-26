# import os
# import uuid
# import json
# from datetime import datetime
# from flask import Flask, request, render_template, send_from_directory
# from werkzeug.utils import secure_filename

# app = Flask(__name__)

# # 上传文件夹和记录文件
# UPLOAD_FOLDER = 'uploads'
# DATA_FILE = 'data.json'
# os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# # 如果记录文件不存在，创建空列表
# if not os.path.exists(DATA_FILE):
#     with open(DATA_FILE, 'w', encoding='utf-8') as f:
#         json.dump([], f)

# app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
# app.config['MAX_CONTENT_LENGTH'] = 10 * 1024 * 1024  # 10MB

# ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'webp'}

# def allowed_file(filename):
#     return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

# @app.route('/')
# def index():
#     return render_template('upload.html')

# @app.route('/upload', methods=['POST'])
# def upload():
#     if 'image' not in request.files:
#         return '没有选择文件', 400

#     file = request.files['image']
#     if file.filename == '':
#         return '文件名为空', 400

#     if not allowed_file(file.filename):
#         return '只允许上传图片 (png, jpg, jpeg, gif, webp)', 400

#     # 生成唯一存储名，保留原扩展名
#     original_ext = os.path.splitext(secure_filename(file.filename))[1]
#     stored_name = uuid.uuid4().hex + original_ext
#     save_path = os.path.join(app.config['UPLOAD_FOLDER'], stored_name)
#     file.save(save_path)

#     # 记录上传信息
#     original_name = file.filename  # 原始的，可能包含中文
#     record = {
#         "stored_name": stored_name,
#         "original_name": original_name,
#         "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
#     }

#     # 读取 -> 追加 -> 写回
#     with open(DATA_FILE, 'r', encoding='utf-8') as f:
#         records = json.load(f)
#     records.append(record)
#     with open(DATA_FILE, 'w', encoding='utf-8') as f:
#         json.dump(records, f, ensure_ascii=False, indent=2)

#     return f'上传成功！<a href="/gallery">去图片大厅看看</a>'

# @app.route('/gallery')
# def gallery():
#     with open(DATA_FILE, 'r', encoding='utf-8') as f:
#         records = json.load(f)
#     # 最新的图片显示在前面
#     records.reverse()
#     return render_template('gallery.html', images=records)

# # 让 uploads 文件夹可以直接通过 /uploads/文件名 访问
# @app.route('/uploads/<filename>')
# def serve_upload(filename):
#     return send_from_directory(UPLOAD_FOLDER, filename)

# if __name__ == '__main__':
#     app.run(debug=True, port=8000)