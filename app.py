import os
import io
import zipfile
import tempfile
from flask import Flask, render_template, request, jsonify, send_file
from markitdown import MarkItDown

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 200 * 1024 * 1024  # 200 MB total

md = MarkItDown()


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/preview")
def preview():
    return render_template("preview.html")


@app.route("/convert", methods=["POST"])
def convert():
    try:
        url = request.form.get("url", "").strip()
        if url:
            result = md.convert(url)
            return jsonify(success=True, markdown=result.text_content, source=url)

        if "file" not in request.files or request.files["file"].filename == "":
            return jsonify(success=False, error="No file or URL provided.")

        f = request.files["file"]
        ext = os.path.splitext(f.filename)[1]

        with tempfile.NamedTemporaryFile(delete=False, suffix=ext) as tmp:
            f.save(tmp.name)
            tmp_path = tmp.name

        try:
            result = md.convert(tmp_path)
            return jsonify(success=True, markdown=result.text_content, source=f.filename)
        finally:
            os.unlink(tmp_path)

    except Exception as exc:
        return jsonify(success=False, error=str(exc))


@app.route("/convert-batch", methods=["POST"])
def convert_batch():
    files = request.files.getlist("files")
    if not files or all(f.filename == "" for f in files):
        return jsonify(success=False, error="No files provided.")

    results = []
    for f in files:
        if f.filename == "":
            continue
        ext = os.path.splitext(f.filename)[1]
        try:
            with tempfile.NamedTemporaryFile(delete=False, suffix=ext) as tmp:
                f.save(tmp.name)
                tmp_path = tmp.name
            try:
                result = md.convert(tmp_path)
                results.append({
                    "source": f.filename,
                    "markdown": result.text_content or "",
                    "success": True,
                })
            finally:
                os.unlink(tmp_path)
        except Exception as exc:
            results.append({
                "source": f.filename,
                "markdown": "",
                "success": False,
                "error": str(exc),
            })

    return jsonify(success=True, results=results)


@app.route("/download-zip", methods=["POST"])
def download_zip():
    data = request.get_json()
    items = data.get("items", [])
    if not items:
        return jsonify(success=False, error="Nothing to zip."), 400

    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as zf:
        seen = {}
        for item in items:
            base = os.path.splitext(item.get("source", "output"))[0]
            if base in seen:
                seen[base] += 1
                name = f"{base} ({seen[base]}).md"
            else:
                seen[base] = 0
                name = f"{base}.md"
            zf.writestr(name, item.get("markdown", ""))

    buf.seek(0)
    return send_file(buf, mimetype="application/zip",
                     as_attachment=True, download_name="markitdown-results.zip")


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5050)
