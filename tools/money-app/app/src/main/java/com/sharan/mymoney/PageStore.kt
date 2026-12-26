package com.sharan.mymoney

import android.content.Context
import androidx.security.crypto.EncryptedFile
import androidx.security.crypto.MasterKeys
import java.io.File

/** Keeps the imported page encrypted (AES-256, key in the phone's Keystore) in app-private storage. */
class PageStore(private val context: Context) {
    private val file = File(context.filesDir, "page.enc")
    private val key = MasterKeys.getOrCreate(MasterKeys.AES256_GCM_SPEC)

    private fun enc() = EncryptedFile.Builder(file, context, key,
        EncryptedFile.FileEncryptionScheme.AES256_GCM_HKDF_4KB).build()

    fun read(): String? = try {
        if (!file.exists()) null else enc().openFileInput().use { String(it.readBytes(), Charsets.UTF_8) }
    } catch (e: Exception) { null }

    fun write(html: String) {
        if (file.exists()) file.delete()
        enc().openFileOutput().use { it.write(html.toByteArray(Charsets.UTF_8)) }
    }

    fun clear() { file.delete() }
}
