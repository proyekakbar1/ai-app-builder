from pathlib import Path
import re

path = Path("app/project-workspace/ProjectWorkspace.html")
html = path.read_text(encoding="utf-8")

old_editor = re.search(
    r'<pre id="code-content"[^>]*>.*?</pre>',
    html,
    flags=re.S
)

if not old_editor:
    raise SystemExit("Area Code Editor tidak ditemukan. File tidak diubah.")

new_editor = '''<textarea
  id="code-content"
  spellcheck="false"
  autocapitalize="off"
  autocomplete="off"
  autocorrect="off"
  wrap="off"
  class="w-full min-h-[55vh] h-full resize-y bg-transparent text-on-surface font-mono text-sm leading-relaxed outline-none border-0 focus:ring-0 whitespace-pre overflow-auto"
  style="tab-size: 4;"
  aria-label="Editor kode"
></textarea>'''

html = html[:old_editor.start()] + new_editor + html[old_editor.end():]

html = html.replace(
    "    let currentProject = null;",
    "    let currentProject = null;\n    let currentFile = null;"
)

html = html.replace(
    "codeContent.textContent = message;",
    "codeContent.value = message;"
)

html = html.replace(
    "codeContent.textContent = data.content || '';",
    "codeContent.value = data.content || '';"
)

html = html.replace(
    "codeContent.textContent = 'Tidak dapat membuka file: ' + error.message;",
    "codeContent.value = 'Tidak dapat membuka file: ' + error.message;"
)

html = html.replace(
    "      activeFilePath.textContent = file;\n\n      try {",
    "      activeFilePath.textContent = file;\n      currentFile = file;\n\n      try {"
)

if "const saveEditorButton" not in html:
    marker = "    const explorer = document.querySelector('aside[aria-label=\"File explorer\"]');"

    if marker not in html:
        raise SystemExit("Lokasi pemasangan tombol Save tidak ditemukan.")

    save_code = '''
    const saveEditorButton = document.createElement('button');
    saveEditorButton.id = 'save-editor-btn';
    saveEditorButton.type = 'button';
    saveEditorButton.textContent = 'Save';
    saveEditorButton.className = 'px-4 py-2 rounded bg-primary text-white text-sm font-semibold';
    saveEditorButton.style.marginLeft = '10px';
    activeFilePath.parentElement.appendChild(saveEditorButton);

    saveEditorButton.addEventListener('click', async () => {
      if (!currentProject || !currentFile) {
        alert('Pilih file proyek terlebih dahulu.');
        return;
      }

      saveEditorButton.disabled = true;
      saveEditorButton.textContent = 'Saving...';

      try {
        const response = await fetch('/api/save', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({
            project: currentProject.name,
            file: currentFile,
            content: codeContent.value
          })
        });

        const result = await response.json();

        if (!response.ok || !result.success) {
          throw new Error(result.message || 'Gagal menyimpan file.');
        }

        saveEditorButton.textContent = 'Saved!';
      } catch (error) {
        alert('Gagal menyimpan: ' + error.message);
        saveEditorButton.textContent = 'Save';
      } finally {
        saveEditorButton.disabled = false;
        setTimeout(() => {
          saveEditorButton.textContent = 'Save';
        }, 1800);
      }
    });
'''
    html = html.replace(marker, marker + "\n" + save_code)

if "codeContent.textContent" in html:
    html = html.replace("codeContent.textContent", "codeContent.value")

path.write_text(html, encoding="utf-8")
print("Editor teks dan tombol Save berhasil dipasang.")
