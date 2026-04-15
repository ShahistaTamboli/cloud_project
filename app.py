from flask import Flask, request, send_file, render_template
from storage import split_file, store_blocks, retrieve_blocks
from encryption import encrypt, decrypt
import os

app = Flask(__name__)

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/upload', methods=['POST'])
def upload():
    try:
        file = request.files['file']
        filename = os.path.basename(file.filename).replace(" ", "_")

        data = file.read()
        encrypted = encrypt(data)
        blocks = split_file(encrypted)

        os.makedirs("nodes/node1", exist_ok=True)
        os.makedirs("nodes/node2", exist_ok=True)
        os.makedirs("nodes/node3", exist_ok=True)

        store_blocks(filename, blocks)

        return render_template("index.html", message="✅ File uploaded successfully!")

    except Exception as e:
        return f"Error: {str(e)}"


@app.route('/download')
def download():
    try:
        encrypted_data, filename = retrieve_blocks()

        if not encrypted_data:
            return "❌ No file found"

        decrypted = decrypt(encrypted_data)

        os.makedirs("downloads", exist_ok=True)
        path = os.path.join("downloads", filename)

        with open(path, "wb") as f:
            f.write(decrypted)

        return send_file(path, as_attachment=True)

    except Exception as e:
        return f"Error: {str(e)}"


if __name__ == "__main__":
    app.run()