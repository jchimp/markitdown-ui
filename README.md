# MarkItDown UI

A lightweight Flask web UI for Microsoft's [MarkItDown](https://github.com/microsoft/markitdown) — convert files and URLs to Markdown, preview the results, and export.

![Convert Page](screenshots/convert.png)

![Preview Page](screenshots/preview.png)

---

## Features

- **Drag-and-drop** or click-to-upload file conversion
- **Batch conversion** — select multiple files, get individual results
- **URL conversion** — YouTube, web pages, etc.
- **Copy / Export** per result — clipboard or `.md` file download
- **Download All as ZIP** for batch results
- **Live Markdown preview** — split-pane editor with rendered output

## Supported Formats

| Category | Formats |
|---|---|
| Documents | PDF, DOCX, DOC, PPTX, PPT, TXT, MD |
| Spreadsheets | XLSX, XLS, CSV |
| Data | JSON, XML, HTML |
| Images | PNG, JPG, GIF, BMP, TIFF |
| Audio | WAV, MP3, M4A |
| Archives | ZIP, RAR, 7Z |
| URLs | YouTube, web pages |

## Install

### Local

Clone the and start the development server:
```bash
git clone https://github.com/jchimp/markitdown-ui.git && cd markitdown-ui
pip install -r requirements.txt
python app.py
```
Open http://localhost:5050

### Docker

Clone the repo and start Docker:
```
git clone https://github.com/jchimp/markitdown-ui.git && cd markitdown-ui
docker compose up -d --build
```

Open http://localhost:5050

## Configuration

|Setting|Location|Default|
|---|---|---|
|Port|`app.py` last line|`5050`|
|Max upload size|`app.py` `MAX_CONTENT_LENGTH`|`200 MB`|
|Default theme|`base.html` `data-bs-theme`|`dark`|
|Page width|`index.html` `.container-tight`|`900px`|

## Dependencies

- https://flask.palletsprojects.com/
- https://github.com/microsoft/markitdown
- https://getbootstrap.com/ (CDN)
- https://marked.js.org/ (CDN)
- https://highlightjs.org/ (CDN)