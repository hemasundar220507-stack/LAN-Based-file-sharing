from flask import Flask, request, send_from_directory, render_template_string
import os

app = Flask(__name__)

# Absolute paths for upload and received folders
UPLOAD_FOLDER = r"C:\.vscode\.vscode\file sharing app\uploads"
RECEIVED_FOLDER = r"C:\.vscode\.vscode\file sharing app\Recieved"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(RECEIVED_FOLDER, exist_ok=True)

# Simple HTML page
HTML_PAGE = """
<!doctype html>
<html>
<head>
    <title>File Sharing App</title>
</head>
<body>
    <h1>Upload File</h1>
    <form method="POST" action="/upload" enctype="multipart/form-data">
        <input type="file" name="file">
        <input type="submit" value="Upload">
    </form>

    <h2>Uploaded Files</h2>
    <ul>
        {% for file in files %}
        <li>
            {{ file }} -
            <a href="/download/{{ file }}">Download</a>
        </li>
        {% endfor %}
    </ul>
</body>
</html>
"""

@app.route('/')
def index():
    files = os.listdir(UPLOAD_FOLDER)
    return render_template_string(HTML_PAGE, files=files)

@app.route('/upload', methods=['POST'])
def upload():
    if 'file' not in request.files:
        return "No file part"
    file = request.files['file']
    if file.filename == '':
        return "No selected file"
    file.save(os.path.join(UPLOAD_FOLDER, file.filename))
    return "File uploaded successfully! <a href='/'>Back</a>"

@app.route('/download/<filename>')
def download(filename):
    # Serve the file from uploads folder
    return send_from_directory(UPLOAD_FOLDER, filename, as_attachment=True)

if __name__ == '__main__':
    # Run on your laptop’s IP so phone can access
    app.run(host='0.0.0.0', port=5000, debug=True)
