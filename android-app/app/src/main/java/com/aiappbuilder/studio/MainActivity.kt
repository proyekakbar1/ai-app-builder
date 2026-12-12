package com.aiappbuilder.studio

import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.compose.foundation.layout.*
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.unit.dp

class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContent {
            MaterialTheme {
                var message by remember {
                    mutableStateOf("Fondasi Android berhasil dijalankan.")
                }
                Surface(modifier = Modifier.fillMaxSize()) {
                    Column(
                        modifier = Modifier.fillMaxSize().padding(24.dp),
                        verticalArrangement = Arrangement.Center,
                        horizontalAlignment = Alignment.CenterHorizontally
                    ) {
                        Text(
                            "AI App Builder Studio",
                            style = MaterialTheme.typography.headlineMedium
                        )
                        Text(message, modifier = Modifier.padding(16.dp))
                        Button(onClick = {
                            message = "Kotlin + Jetpack Compose siap dikembangkan."
                        }) {
                            Text("Uji Aplikasi")
                        }
                    }
                }
            }
        }
    }
}
