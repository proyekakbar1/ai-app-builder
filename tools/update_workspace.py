from pathlib import Path

path = Path("app/project-workspace/ProjectWorkspace.html")
html = path.read_text(encoding="utf-8")

start = html.rfind("  <script>\n    const tabCode")
if start == -1:
    raise SystemExit("Script Workspace lama tidak ditemukan. File tidak diubah.")

end = html.find("  </script>", start)
if end == -1:
    raise SystemExit("Penutup script tidak ditemukan. File tidak diubah.")

end += len("  </script>")

new_script = r'''  <script>
    const tabCode = document.getElementById('tab-code');
    const tabPreview = document.getElementById('tab-preview');
    const panelCode = document.getElementById('panel-code');
    const panelPreview = document.getElementById('panel-preview');
    const codeContent = document.getElementById('code-content');
    const activeFilePath = document.getElementById('active-file-path');
    const explorer = document.querySelector('aside[aria-label="File explorer"]');

    let currentProject = null;

    function showTab(code) {
      panelCode.toggleAttribute('hidden', !code);
      panelPreview.toggleAttribute('hidden', code);
      tabCode.className = code
        ? 'px-gutter-md py-gutter-xs rounded bg-surface-container-lowest text-primary font-label text-label-md border border-outline-variant'
        : 'px-gutter-md py-gutter-xs rounded text-on-surface-variant hover:text-on-surface font-label text-label-md';
      tabPreview.className = !code
        ? 'px-gutter-md py-gutter-xs rounded bg-surface-container-lowest text-primary font-label text-label-md border border-outline-variant'
        : 'px-gutter-md py-gutter-xs rounded text-on-surface-variant hover:text-on-surface font-label text-label-md';
    }

    tabCode.addEventListener('click', () => showTab(true));
    tabPreview.addEventListener('click', () => showTab(false));

    function setEditor(message) {
      activeFilePath.textContent = message;
      codeContent.textContent = message;
    }

    function updateHeader(project) {
      const heading = document.querySelector('header h1');
      if (heading) heading.textContent = project.name;

      const subtitle = heading && heading.parentElement
        ? heading.parentElement.querySelector('span')
        : null;

      if (subtitle) subtitle.textContent = project.type || 'Project';
    }

    function renderFiles(project) {
      const directDivs = explorer.querySelectorAll(':scope > div');
      const fileArea = directDivs[1];

      if (!fileArea) {
        setEditor('File Explorer tidak ditemukan.');
        return;
      }

      fileArea.innerHTML = '';

      const folder = document.createElement('div');
      folder.className = 'flex items-center gap-gutter-xs px-gutter-sm py-gutter-xs text-on-surface-variant';
      folder.textContent = '📁 ' + project.name;
      fileArea.appendChild(folder);

      project.files.forEach((file, index) => {
        const button = document.createElement('button');
        button.type = 'button';
        button.className = 'file-btn flex items-center gap-gutter-xs px-gutter-sm py-gutter-xs rounded text-on-surface-variant hover:bg-surface-container text-left';
        button.textContent = '📄 ' + file;
        button.addEventListener('click', () => loadFile(project.name, file, button));
        fileArea.appendChild(button);

        if (index === 0) {
          loadFile(project.name, file, button);
        }
      });

      if (!project.files.length) {
        setEditor('Belum ada file dalam proyek ini.');
      }
    }

    async function loadFile(projectName, file, button) {
      setEditor('Memuat ' + file + ' ...');

      document.querySelectorAll('.file-btn').forEach(item => {
        item.className = item === button
          ? 'file-btn flex items-center gap-gutter-xs px-gutter-sm py-gutter-xs rounded bg-surface-container-high text-primary text-left'
          : 'file-btn flex items-center gap-gutter-xs px-gutter-sm py-gutter-xs rounded text-on-surface-variant hover:bg-surface-container text-left';
      });

      activeFilePath.textContent = file;

      try {
        const url = '/api/file?project=' + encodeURIComponent(projectName)
          + '&file=' + encodeURIComponent(file);

        const response = await fetch(url);
        const data = await response.json();

        if (!response.ok || data.success === false) {
          throw new Error(data.error || data.message || 'Gagal membaca file.');
        }

        codeContent.textContent = data.content || '';
      } catch (error) {
        codeContent.textContent = 'Tidak dapat membuka file: ' + error.message;
      }
    }

    async function selectProject(projectName, projects) {
      const project = projects.find(item => item.name === projectName);
      if (!project) return;

      currentProject = project;
      updateHeader(project);
      renderFiles(project);
    }

    async function loadProjects() {
      setEditor('Memuat daftar proyek ...');

      try {
        const response = await fetch('/api/projects');
        const data = await response.json();

        if (!response.ok) {
          throw new Error('Server gagal mengambil daftar proyek.');
        }

        const projects = Array.isArray(data) ? data : (data.projects || []);

        const directDivs = explorer.querySelectorAll(':scope > div');
        const fileArea = directDivs[1];

        if (!fileArea) throw new Error('Area File Explorer tidak ditemukan.');

        const select = document.createElement('select');
        select.id = 'workspace-project-select';
        select.className = 'w-full mb-3 rounded border border-outline-variant bg-surface-container px-2 py-2 text-sm text-on-surface';

        const placeholder = document.createElement('option');
        placeholder.value = '';
        placeholder.textContent = 'Pilih proyek';
        select.appendChild(placeholder);

        projects.forEach(project => {
          const option = document.createElement('option');
          option.value = project.name;
          option.textContent = project.name;
          select.appendChild(option);
        });

        fileArea.innerHTML = '';
        fileArea.appendChild(select);

        select.addEventListener('change', () => {
          selectProject(select.value, projects);
        });

        if (!projects.length) {
          setEditor('Belum ada proyek. Buat proyek melalui AI App Generator.');
          return;
        }

        select.value = projects[0].name;
        selectProject(projects[0].name, projects);
      } catch (error) {
        setEditor('Gagal memuat proyek: ' + error.message);
      }
    }

    const syncButton = document.getElementById('sync-btn');
    if (syncButton) {
      syncButton.addEventListener('click', () => {
        const label = document.getElementById('sync-label');
        if (label) label.textContent = 'GitHub Sync belum tersedia';
      });
    }

    loadProjects();
  </script>'''

html = html[:start] + new_script + html[end:]
path.write_text(html, encoding="utf-8")
print("Workspace berhasil diperbarui.")
