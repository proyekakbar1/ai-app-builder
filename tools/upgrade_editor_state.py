from pathlib import Path
import re

path = Path("app/project-workspace/ProjectWorkspace.html")
html = path.read_text(encoding="utf-8")

# Tambahkan indikator status
marker = "    activeFilePath.parentElement.appendChild(saveEditorButton);"
if marker not in html:
    raise SystemExit("Tombol Save tidak ditemukan. Tidak ada perubahan.")

if "editor-save-status" not in html:
    html = html.replace(
        marker,
        marker + """
    const editorStatus = document.createElement('span');
    editorStatus.id = 'editor-save-status';
    editorStatus.textContent = 'Belum ada file';
    editorStatus.className = 'ml-3 text-xs text-on-surface-variant';
    activeFilePath.parentElement.appendChild(editorStatus);
"""
    )

# Tambahkan status internal editor
marker = "    let currentFile = null;"
if marker not in html:
    raise SystemExit("Deklarasi currentFile tidak ditemukan.")

if "let savedContent = '';" not in html:
    html = html.replace(
        marker,
        marker + """
    let savedContent = '';
    let isSaving = false;

    function updateEditorState() {
      const dirty = currentFile !== null &&
        codeContent.value !== savedContent;

      editorStatus.textContent = isSaving
        ? 'Saving...'
        : dirty ? 'Unsaved changes' : currentFile ? 'Saved' : 'Belum ada file';

      editorStatus.className = dirty
        ? 'ml-3 text-xs text-error'
        : 'ml-3 text-xs text-on-surface-variant';

      saveEditorButton.disabled = !dirty || isSaving;
      saveEditorButton.textContent = isSaving ? 'Saving...' : 'Save';
      saveEditorButton.style.opacity = saveEditorButton.disabled ? '0.55' : '1';
    }

    codeContent.addEventListener('input', updateEditorState);

    window.addEventListener('beforeunload', (event) => {
      if (currentFile !== null && codeContent.value !== savedContent) {
        event.preventDefault();
        event.returnValue = '';
      }
    });
"""
    )

# Ganti fungsi Save
pattern = r"    saveEditorButton\.addEventListener\('click', async \(\) => \{.*?\n    \}\);"
replacement = """    saveEditorButton.addEventListener('click', async () => {
      if (!currentProject || !currentFile || isSaving) return;

      const projectAtSave = currentProject.name;
      const fileAtSave = currentFile;
      const contentAtSave = codeContent.value;

      isSaving = true;
      updateEditorState();

      try {
        const response = await fetch('/api/save', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({
            project: projectAtSave,
            file: fileAtSave,
            content: contentAtSave
          })
        });

        const result = await response.json();

        if (!response.ok || !result.success) {
          throw new Error(result.message || 'Gagal menyimpan file.');
        }

        savedContent = contentAtSave;
      } catch (error) {
        alert('Gagal menyimpan: ' + error.message);
      } finally {
        isSaving = false;
        updateEditorState();
      }
    });"""

html, count = re.subn(pattern, replacement, html, count=1, flags=re.S)
if count != 1:
    raise SystemExit("Fungsi Save tidak berhasil diperbarui.")

# Perbarui setEditor
old = """    function setEditor(message) {
      activeFilePath.textContent = message;
      codeContent.value = message;
    }"""
new = """    function setEditor(message) {
      activeFilePath.textContent = message;
      codeContent.value = message;
      savedContent = message;
      updateEditorState();
    }"""
if old not in html:
    raise SystemExit("Fungsi setEditor tidak ditemukan.")
html = html.replace(old, new, 1)

# Ganti fungsi loadFile
start = html.find("    async function loadFile(")
end = html.find("    async function selectProject(", start)
if start < 0 or end < 0:
    raise SystemExit("Fungsi loadFile/selectProject tidak ditemukan.")

new_load = """    async function loadFile(projectName, file, button) {
      if (currentFile !== null && codeContent.value !== savedContent) {
        const discard = confirm(
          'Ada perubahan yang belum disimpan. Buang perubahan dan buka file lain?'
        );
        if (!discard) return;
      }

      setEditor('Memuat ' + file + ' ...');

      document.querySelectorAll('.file-btn').forEach(item => {
        item.className = item === button
          ? 'file-btn flex items-center gap-gutter-xs px-gutter-sm py-gutter-xs rounded bg-surface-container-high text-primary text-left'
          : 'file-btn flex items-center gap-gutter-xs px-gutter-sm py-gutter-xs rounded text-on-surface-variant hover:bg-surface-container text-left';
      });

      try {
        const url = '/api/file?project=' + encodeURIComponent(projectName)
          + '&file=' + encodeURIComponent(file);

        const response = await fetch(url);
        const data = await response.json();

        if (!response.ok || data.success === false) {
          throw new Error(data.error || data.message || 'Gagal membaca file.');
        }

        currentFile = file;
        activeFilePath.textContent = file;
        codeContent.value = data.content || '';
        savedContent = codeContent.value;
        updateEditorState();
      } catch (error) {
        currentFile = null;
        activeFilePath.textContent = file;
        codeContent.value = 'Tidak dapat membuka file: ' + error.message;
        savedContent = codeContent.value;
        updateEditorState();
      }
    }

"""
html = html[:start] + new_load + html[end:]

# Lindungi pergantian proyek
old = """      currentProject = project;
      updateHeader(project);
      renderFiles(project);"""
new = """      if (currentFile !== null && codeContent.value !== savedContent) {
        const discard = confirm(
          'Ada perubahan yang belum disimpan. Buang perubahan dan ganti proyek?'
        );
        if (!discard) {
          const selector = document.getElementById('workspace-project-select');
          if (selector && currentProject) selector.value = currentProject.name;
          return;
        }
      }

      currentProject = project;
      currentFile = null;
      savedContent = '';
      updateHeader(project);
      renderFiles(project);"""
if old not in html:
    raise SystemExit("Bagian selectProject tidak ditemukan.")
html = html.replace(old, new, 1)

path.write_text(html, encoding="utf-8")
print("Upgrade editor berhasil dipasang.")
