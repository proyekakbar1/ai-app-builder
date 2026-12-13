package com.aiappbuilder.studio

import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.compose.foundation.layout.*
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.*
import androidx.compose.runtime.*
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

@Composable
fun ProjectsPage() {
    Text(
        "My Projects",
        style = MaterialTheme.typography.headlineMedium
    )
    Text("Halaman workspace proyek Android.")

    Card(modifier = Modifier.fillMaxWidth()) {
        Column(
            modifier = Modifier.padding(18.dp),
            verticalArrangement = Arrangement.spacedBy(8.dp)
        ) {
            Text("Belum ada proyek yang dimuat.")
            Text(
                "Daftar proyek akan dihubungkan ke backend AI App Builder Studio pada tahap integrasi berikutnya."
            )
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
