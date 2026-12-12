from pathlib import Path

path = Path("app/project-workspace/ProjectWorkspace.html")
html = path.read_text(encoding="utf-8")

if "CodeMirror.fromTextArea" in html:
    raise SystemExit("CodeMirror tampaknya sudah terpasang. Dibatalkan agar tidak duplikat.")

# 1. Pasang stylesheet CodeMirror
head_marker = "</head>"
if head_marker not in html:
    raise SystemExit("Penutup HEAD tidak ditemukan.")

css = """
  <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/codemirror/5.65.16/codemirror.min.css">
  <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/codemirror/5.65.16/theme/material-darker.min.css">
  <style>
    .CodeMirror {
      height: 55vh;
      min-height: 380px;
      width: 100%;
      font-family: 'Source Code Pro', monospace;
      font-size: 13px;
      line-height: 1.6;
      border-radius: 6px;
      background: #080E1D;
    }
    .CodeMirror-gutters {
      background: #101729;
      border-right: 1px solid #434655;
    }
    .CodeMirror-linenumber {
      color: #81899d;
    }
    .CodeMirror-cursor {
      border-left: 2px solid #B4C5FF;
    }
    .CodeMirror-selected {
      background: #263858 !important;
    }
  </style>
"""
html = html.replace(head_marker, css + "\n" + head_marker, 1)

# 2. Muat library dan mode bahasa sebelum script Workspace
script_marker = "  <script>\n    const tabCode"
if script_marker not in html:
    raise SystemExit("Script utama Workspace tidak ditemukan.")

libraries = """
  <script src="https://cdnjs.cloudflare.com/ajax/libs/codemirror/5.65.16/codemirror.min.js"></script>
  <script src="https://cdnjs.cloudflare.com/ajax/libs/codemirror/5.65.16/mode/xml/xml.min.js"></script>
  <script src="https://cdnjs.cloudflare.com/ajax/libs/codemirror/5.65.16/mode/javascript/javascript.min.js"></script>
  <script src="https://cdnjs.cloudflare.com/ajax/libs/codemirror/5.65.16/mode/css/css.min.js"></script>
  <script src="https://cdnjs.cloudflare.com/ajax/libs/codemirror/5.65.16/mode/htmlmixed/htmlmixed.min.js"></script>
  <script src="https://cdnjs.cloudflare.com/ajax/libs/codemirror/5.65.16/mode/python/python.min.js"></script>
  <script src="https://cdnjs.cloudflare.com/ajax/libs/codemirror/5.65.16/mode/markdown/markdown.min.js"></script>
  <script src="https://cdnjs.cloudflare.com/ajax/libs/codemirror/5.65.16/mode/yaml/yaml.min.js"></script>
  <script src="https://cdnjs.cloudflare.com/ajax/libs/codemirror/5.65.16/mode/sql/sql.min.js"></script>

"""
html = html.replace(script_marker, libraries + script_marker, 1)

# 3. Ganti referensi textarea dengan adapter CodeMirror
old = "    const codeContent = document.getElementById('code-content');"
new = """    const editorTextarea = document.getElementById('code-content');

    if (!window.CodeMirror) {
      throw new Error('CodeMirror gagal dimuat. Periksa koneksi internet.');
    }

    const codeMirror = CodeMirror.fromTextArea(editorTextarea, {
      theme: 'material-darker',
      lineNumbers: true,
      lineWrapping: false,
      indentUnit: 2,
      tabSize: 2,
      indentWithTabs: false,
      autofocus: false,
      viewportMargin: 20,
      extraKeys: {
        'Tab': 'indentMore',
        'Shift-Tab': 'indentLess'
      }
    });

    codeMirror.setSize('100%', '55vh');

    // Adapter agar fungsi Save lama tetap menggunakan .value
    const codeContent = {
      get value() {
        return codeMirror.getValue();
      },
      set value(value) {
        codeMirror.setValue(value == null ? '' : String(value));
      },
      addEventListener(type, callback) {
        if (type === 'input') {
          codeMirror.on('change', callback);
        }
      }
    };

    function editorModeForFile(file) {
      const ext = (file || '').split('.').pop().toLowerCase();

      const modes = {
        html: 'htmlmixed',
        htm: 'htmlmixed',
        css: 'css',
        js: 'javascript',
        mjs: 'javascript',
        cjs: 'javascript',
        py: 'python',
        json: 'application/json',
        md: 'markdown',
        xml: 'xml',
        yaml: 'yaml',
        yml: 'yaml',
        sql: 'text/x-sql'
      };

      return modes[ext] || 'null';
    }
"""
if old not in html:
    raise SystemExit("Deklarasi codeContent tidak ditemukan.")

html = html.replace(old, new, 1)

# 4. Atur bahasa setiap file dibuka
marker = "        currentFile = file;\n        activeFilePath.textContent = file;"
replacement = """        currentFile = file;
        codeMirror.setOption('mode', editorModeForFile(file));
        activeFilePath.textContent = file;"""

if marker not in html:
    raise SystemExit("Lokasi pengaturan file aktif tidak ditemukan.")

html = html.replace(marker, replacement, 1)

path.write_text(html, encoding="utf-8")
print("CodeMirror berhasil dipasang pada Workspace.")
