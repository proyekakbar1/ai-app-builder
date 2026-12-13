package com.aiappbuilder.studio

import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.compose.foundation.layout.*
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.*
import androidx.compose.runtime.*
import java.io.IOException
import java.net.URL
import java.net.HttpURLConnection
import org.json.JSONObject
import kotlinx.coroutines.withContext
import kotlinx.coroutines.Dispatchers
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.ui.Modifier
import androidx.compose.ui.unit.dp

class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContent {
            MaterialTheme {
                StudioApp()
            }
        }
    }
}

@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun StudioApp() {
    var selectedPage by remember { mutableStateOf("Home") }

    val pages = listOf("Home", "Projects", "AI", "Build")
    val icons = listOf("⌂", "▤", "✦", "⚙")

    Scaffold(
        topBar = {
            TopAppBar(
                title = {
                    Text("AI App Builder Studio")
                }
            )
        },
        bottomBar = {
            NavigationBar {
                pages.forEachIndexed { index, page ->
                    NavigationBarItem(
                        selected = selectedPage == page,
                        onClick = { selectedPage = page },
                        icon = {
                            Text(icons[index])
                        },
                        label = {
                            Text(page)
                        }
                    )
                }
            }
        }
    ) { padding ->
        Column(
            modifier = Modifier
                .fillMaxSize()
                .padding(padding)
                .verticalScroll(rememberScrollState())
                .padding(20.dp),
            verticalArrangement = Arrangement.spacedBy(16.dp)
        ) {
            when (selectedPage) {
                "Home" -> HomePage(
                    onProjects = { selectedPage = "Projects" },
                    onAI = { selectedPage = "AI" },
                    onBuild = { selectedPage = "Build" }
                )
                "Projects" -> ProjectsPage()
                "AI" -> AssistantPage()
                "Build" -> BuildPage()
            }
        }
    }
}

@Composable
fun HomePage(
    onProjects: () -> Unit,
    onAI: () -> Unit,
    onBuild: () -> Unit
) {
    Text(
        "Welcome back!",
        style = MaterialTheme.typography.headlineMedium
    )

    Text(
        "Bangun aplikasi dan kelola proyek dari satu tempat."
    )

    Card(modifier = Modifier.fillMaxWidth()) {
        Column(
            modifier = Modifier.padding(20.dp),
            verticalArrangement = Arrangement.spacedBy(8.dp)
        ) {
            Text(
                "AI App Builder Studio",
                style = MaterialTheme.typography.titleLarge
            )
            Text("Android Edition")
            Text("Kotlin + Jetpack Compose")
            Text("Dashboard Android berhasil diaktifkan.")
        }
    }

    Text(
        "Workspace",
        style = MaterialTheme.typography.titleLarge
    )

    FeatureCard(
        title = "Projects",
        description = "Lihat dan kelola proyek aplikasi.",
        action = "Buka Projects",
        onClick = onProjects
    )

    FeatureCard(
        title = "AI Assistant",
        description = "Persiapan integrasi asisten AI Groq.",
        action = "Buka AI Assistant",
        onClick = onAI
    )

    FeatureCard(
        title = "Build & Deploy",
        description = "Persiapan pengelolaan proses build.",
        action = "Buka Build",
        onClick = onBuild
    )
}

@Composable
fun FeatureCard(
    title: String,
    description: String,
    action: String,
    onClick: () -> Unit
) {
    Card(modifier = Modifier.fillMaxWidth()) {
        Column(
            modifier = Modifier.padding(18.dp),
            verticalArrangement = Arrangement.spacedBy(8.dp)
        ) {
            Text(
                title,
                style = MaterialTheme.typography.titleMedium
            )
            Text(description)
            Button(onClick = onClick) {
                Text(action)
            }
        }
    }
}


data class ProjectItem(
    val name: String,
    val type: String,
    val files: List<String>
)

suspend fun fetchProjects(): List<ProjectItem> = withContext(Dispatchers.IO) {
    val connection = (URL("http://127.0.0.1:8080/api/projects")
        .openConnection() as HttpURLConnection)

    try {
        connection.requestMethod = "GET"
        connection.connectTimeout = 10000
        connection.readTimeout = 15000

        val code = connection.responseCode
        if (code !in 200..299) {
            throw IOException("Server merespons HTTP $code")
        }

        val body = connection.inputStream.bufferedReader().use { it.readText() }
        val array = JSONObject(body).optJSONArray("projects")
            ?: return@withContext emptyList()

        (0 until array.length()).mapNotNull { index ->
            val item = array.optJSONObject(index) ?: return@mapNotNull null
            val filesArray = item.optJSONArray("files")
            val files = if (filesArray == null) emptyList()
                else (0 until filesArray.length()).map { filesArray.optString(it) }

            ProjectItem(
                name = item.optString("name", "Untitled"),
                type = item.optString("type", "Project"),
                files = files
            )
        }
    } finally {
        connection.disconnect()
    }
}

@Composable
fun ProjectsPage() {
    var projects by remember { mutableStateOf<List<ProjectItem>>(emptyList()) }
    var loading by remember { mutableStateOf(true) }
    var error by remember { mutableStateOf<String?>(null) }
    var refreshKey by remember { mutableStateOf(0) }

    LaunchedEffect(refreshKey) {
        loading = true
        error = null

        try {
            projects = fetchProjects()
        } catch (e: Exception) {
            error = e.message ?: "Tidak dapat menghubungi backend."
        } finally {
            loading = false
        }
    }

    Text(
        "My Projects",
        style = MaterialTheme.typography.headlineMedium
    )

    Text("Daftar proyek dari backend AI App Builder Studio.")

    OutlinedButton(
        onClick = { refreshKey++ },
        enabled = !loading
    ) {
        Text("Refresh Projects")
    }

    if (loading) {
        CircularProgressIndicator()
        Text("Memuat proyek...")
    } else if (error != null) {
        Text(
            "Koneksi gagal: $error",
            color = MaterialTheme.colorScheme.error
        )
        Text("Pastikan backend Termux berjalan pada port 8080.")
    } else if (projects.isEmpty()) {
        Text("Belum ada proyek di backend.")
    } else {
        Text(
            "${projects.size} proyek ditemukan",
            style = MaterialTheme.typography.titleMedium
        )

        projects.forEach { project ->
            Card(modifier = Modifier.fillMaxWidth()) {
                Column(
                    modifier = Modifier.padding(18.dp),
                    verticalArrangement = Arrangement.spacedBy(8.dp)
                ) {
                    Text(
                        project.name,
                        style = MaterialTheme.typography.titleLarge
                    )
                    Text(project.type)
                    Text("File (${project.files.size}):")
                    project.files.forEach { file ->
                        Text("• $file")
                    }
                }
            }
        }
    }
}


@Composable
fun AssistantPage() {
    Text(
        "AI Assistant",
        style = MaterialTheme.typography.headlineMedium
    )

    Card(modifier = Modifier.fillMaxWidth()) {
        Column(
            modifier = Modifier.padding(18.dp),
            verticalArrangement = Arrangement.spacedBy(8.dp)
        ) {
            Text("AI Integration")
            Text(
                "Halaman ini disiapkan untuk integrasi Groq AI."
            )
            Text(
                "Koneksi backend dan percakapan AI belum diaktifkan."
            )
        }
    }
}

@Composable
fun BuildPage() {
    Text(
        "Build & Deploy",
        style = MaterialTheme.typography.headlineMedium
    )

    Card(modifier = Modifier.fillMaxWidth()) {
        Column(
            modifier = Modifier.padding(18.dp),
            verticalArrangement = Arrangement.spacedBy(8.dp)
        ) {
            Text("Android Build Workspace")
            Text("Build APK melalui GitHub Actions sudah tersedia.")
            Text(
                "Integrasi kontrol build langsung dari aplikasi akan dikembangkan berikutnya."
            )
        }
    }
}
