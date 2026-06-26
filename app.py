# import os
# import uuid
# from flask import Flask, request, render_template
# from werkzeug.utils import secure_filename

# app = Flask(__name__)

# # 配置上传文件夹
# UPLOAD_FOLDER = 'uploads'
# os.makedirs(UPLOAD_FOLDER, exist_ok=True)  # 自动创建，没有也不报错
# app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# # 限制上传文件最大 10MB
# app.config['MAX_CONTENT_LENGTH'] = 10 * 1024 * 1024

# # 只允许这些图片格式
# ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'webp'}

# def allowed_file(filename):
#     """检查扩展名是否在白名单内"""
#     return '.' in filename and \
#            filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

# # 根路径：显示上传页面
# @app.route('/')
# def index():
#     return render_template('upload.html')

# # 上传接口（POST）
# @app.route('/upload', methods=['POST'])
# def upload():
#     # 检查请求中是否有名为 'image' 的文件
#     if 'image' not in request.files:
#         return '没有选择文件', 400

#     file = request.files['image']
#     if file.filename == '':
#         return '文件名为空', 400

#     if not allowed_file(file.filename):
#         return '只允许上传图片 (png, jpg, jpeg, gif, webp)', 400

#     # 生成安全的文件名：保留原始扩展名，前面加随机串防猜测
#     original_ext = os.path.splitext(secure_filename(file.filename))[1]
#     safe_name = uuid.uuid4().hex + original_ext
#     save_path = os.path.join(app.config['UPLOAD_FOLDER'], safe_name)

#     # 保存文件
#     file.save(save_path)

#     return f'上传成功！保存在：{save_path}'

# if __name__ == '__main__':
#     app.run(debug=True,port=8000)
# #最好的方法就是自己先用自己的写法练一遍
import os
import uuid
import json
from datetime import datetime
from flask import Flask, request, render_template, send_from_directory,redirect
from werkzeug.utils import secure_filename

app = Flask(__name__)

# 上传文件夹和记录文件
UPLOAD_FOLDER = 'uploads'
DATA_FILE = 'data.json'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# 如果记录文件不存在，创建空列表
if not os.path.exists(DATA_FILE):
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump([], f)

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = 10 * 1024 * 1024  # 10MB

ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'webp'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/')
def index():
    return render_template('upload.html')

@app.route('/upload', methods=['POST'])
def upload():
    if 'image' not in request.files:
        return '没有选择文件', 400

    file = request.files['image']
    if file.filename == '':
        return '文件名为空', 400

    if not allowed_file(file.filename):
        return '只允许上传图片 (png, jpg, jpeg, gif, webp)', 400

    original_ext = os.path.splitext(secure_filename(file.filename))[1]
    stored_name = uuid.uuid4().hex + original_ext
    save_path = os.path.join(app.config['UPLOAD_FOLDER'], stored_name)
    file.save(save_path)

    original_name = file.filename
    record = {
        "stored_name": stored_name,
        "original_name": original_name,
        "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    with open(DATA_FILE, 'r', encoding='utf-8') as f:
        records = json.load(f)
    records.append(record)
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(records, f, ensure_ascii=False, indent=2)

    return redirect('/gallery')   # ← 这里，唯一出口

@app.route('/gallery')
def gallery():
    with open(DATA_FILE, 'r', encoding='utf-8') as f:
        records = json.load(f)
    # 最新的图片显示在前面
    records.reverse()
    return render_template('gallery.html', images=records)

# 让 uploads 文件夹可以直接通过 /uploads/文件名 访问
@app.route('/uploads/<filename>')
def serve_upload(filename):
    return send_from_directory(UPLOAD_FOLDER, filename)

if __name__ == '__main__':
    app.run(debug=True, port=8000)