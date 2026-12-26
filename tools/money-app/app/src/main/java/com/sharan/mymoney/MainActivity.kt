package com.sharan.mymoney

import android.annotation.SuppressLint
import android.app.KeyguardManager
import android.content.Intent
import android.graphics.Color
import android.graphics.Typeface
import android.net.Uri
import android.os.Bundle
import android.os.Handler
import android.os.Looper
import android.os.SystemClock
import android.provider.Settings
import android.view.Gravity
import android.view.View
import android.view.ViewGroup
import android.view.WindowManager
import android.webkit.JavascriptInterface
import android.webkit.WebResourceRequest
import android.webkit.WebResourceResponse
import android.webkit.WebSettings
import android.webkit.WebView
import android.webkit.WebViewClient
import android.widget.Button
import android.widget.FrameLayout
import android.widget.LinearLayout
import android.widget.PopupMenu
import android.widget.TextView
import android.widget.Toast
import androidx.activity.OnBackPressedCallback
import androidx.activity.result.contract.ActivityResultContracts
import androidx.appcompat.app.AlertDialog
import androidx.appcompat.app.AppCompatActivity
import androidx.biometric.BiometricManager.Authenticators.BIOMETRIC_WEAK
import androidx.biometric.BiometricManager.Authenticators.DEVICE_CREDENTIAL
import androidx.biometric.BiometricPrompt
import androidx.core.content.ContextCompat
import java.io.ByteArrayInputStream

/**
 * My Money: shows the "Where my money is" page as a real app.
 *
 * The app ships with no money details at all. The page is imported on the phone from a file,
 * kept encrypted in the app's private storage, and shown only after fingerprint, face or the
 * phone's PIN. The app has no internet permission, so nothing can leave the phone.
 */
class MainActivity : AppCompatActivity() {

    private lateinit var store: PageStore
    private lateinit var web: WebView
    private lateinit var lockView: LinearLayout
    private lateinit var lockText: TextView
    private lateinit var menuBtn: TextView

    private var unlocked = false
    private var stoppedAt = 0L
    private var pendingImport: Uri? = null
    private var prompting = false
    private lateinit var prompt: BiometricPrompt

    private val pickFile = registerForActivityResult(ActivityResultContracts.OpenDocument()) { uri ->
        if (uri != null) { if (unlocked) importFrom(uri) else pendingImport = uri }
    }

    @SuppressLint("SetJavaScriptEnabled")
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        // Hide the page from the recent-apps preview and from screenshots.
        window.setFlags(WindowManager.LayoutParams.FLAG_SECURE, WindowManager.LayoutParams.FLAG_SECURE)
        store = PageStore(this)
        makePrompt()

        val root = FrameLayout(this)
        root.setBackgroundColor(Color.parseColor("#0a2540"))

        web = WebView(this)
        web.settings.apply {
            javaScriptEnabled = true
            domStorageEnabled = true
            allowFileAccess = false
            allowContentAccess = false
            blockNetworkLoads = true
            cacheMode = WebSettings.LOAD_NO_CACHE
            textZoom = 100
        }
        web.webViewClient = object : WebViewClient() {
            override fun shouldOverrideUrlLoading(view: WebView, request: WebResourceRequest): Boolean {
                // Same-page tab links (#investments etc.) stay; anything else is ignored.
                return request.url.host != BASE_HOST
            }

            override fun shouldInterceptRequest(view: WebView, request: WebResourceRequest): WebResourceResponse? {
                // Nothing is ever fetched from the internet (fonts fall back to the phone's own).
                return WebResourceResponse("text/plain", "utf-8", ByteArrayInputStream(ByteArray(0)))
            }
        }
        web.addJavascriptInterface(Bridge(), "MyMoney")
        web.visibility = View.INVISIBLE
        root.addView(web, FrameLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.MATCH_PARENT))

        // Small menu button, top right, over the dark header.
        menuBtn = TextView(this).apply {
            text = "⋮"
            textSize = 26f
            setTextColor(Color.WHITE)
            gravity = Gravity.CENTER
            contentDescription = "Menu"
            setOnClickListener { showMenu(it) }
            visibility = View.GONE
        }
        val d = resources.displayMetrics.density
        root.addView(menuBtn, FrameLayout.LayoutParams((48 * d).toInt(), (48 * d).toInt(), Gravity.TOP or Gravity.END).apply {
            topMargin = (4 * d).toInt(); rightMargin = (4 * d).toInt()
        })

        lockView = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            gravity = Gravity.CENTER
            setBackgroundColor(Color.parseColor("#0a2540"))
            setPadding((32 * d).toInt(), 0, (32 * d).toInt(), 0)
            isClickable = true
        }
        val title = TextView(this).apply {
            text = "My Money"
            textSize = 32f
            setTextColor(Color.WHITE)
            typeface = Typeface.DEFAULT_BOLD
            gravity = Gravity.CENTER
        }
        lockText = TextView(this).apply {
            text = "Locked. Use your fingerprint or phone PIN to open."
            textSize = 17f
            setTextColor(Color.parseColor("#c9ddf0"))
            gravity = Gravity.CENTER
            setPadding(0, (12 * d).toInt(), 0, (24 * d).toInt())
        }
        val unlockBtn = Button(this).apply {
            text = "Unlock"
            textSize = 18f
            setOnClickListener { askToUnlock() }
        }
        lockView.addView(title)
        lockView.addView(lockText)
        lockView.addView(unlockBtn)
        root.addView(lockView, FrameLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.MATCH_PARENT))

        setContentView(root)

        onBackPressedDispatcher.addCallback(this, object : OnBackPressedCallback(true) {
            override fun handleOnBackPressed() {
                if (unlocked && web.canGoBack()) web.goBack() else finish()
            }
        })

        takeShared(intent)
    }

    override fun onNewIntent(intent: Intent) {
        super.onNewIntent(intent)
        takeShared(intent)
        if (unlocked) pendingImport?.let { pendingImport = null; confirmImport(it) }
    }

    override fun onStart() {
        super.onStart()
        // Lock again if the app was in the background for more than a minute.
        if (unlocked && stoppedAt > 0 && SystemClock.elapsedRealtime() - stoppedAt > RELOCK_MS) lock()
        if (!unlocked) Handler(Looper.getMainLooper()).post { askToUnlock() }
    }

    override fun onStop() {
        super.onStop()
        stoppedAt = SystemClock.elapsedRealtime()
    }

    private fun takeShared(i: Intent?) {
        i ?: return
        val uri: Uri? = when (i.action) {
            Intent.ACTION_VIEW -> i.data
            Intent.ACTION_SEND -> if (android.os.Build.VERSION.SDK_INT >= 33)
                i.getParcelableExtra(Intent.EXTRA_STREAM, Uri::class.java)
            else @Suppress("DEPRECATION") i.getParcelableExtra(Intent.EXTRA_STREAM)
            else -> null
        }
        if (uri != null) pendingImport = uri
        setIntent(Intent(Intent.ACTION_MAIN))
    }

    private fun lock() {
        unlocked = false
        web.visibility = View.INVISIBLE
        menuBtn.visibility = View.GONE
        web.loadUrl("about:blank")
        lockView.visibility = View.VISIBLE
    }

    private fun askToUnlock() {
        if (unlocked || prompting || isFinishing) return
        val km = getSystemService(KeyguardManager::class.java)
        if (km == null || !km.isDeviceSecure) {
            lockText.text = "To keep your money details safe, first set a screen lock (PIN, pattern or fingerprint) on this phone, then come back."
            AlertDialog.Builder(this)
                .setTitle("Set a screen lock first")
                .setMessage("My Money opens only after your fingerprint or phone PIN. This phone has no screen lock yet.")
                .setPositiveButton("Open settings") { _, _ -> startActivity(Intent(Settings.ACTION_SECURITY_SETTINGS)) }
                .setNegativeButton("Not now", null)
                .show()
            return
        }
        prompting = true
        val info = BiometricPrompt.PromptInfo.Builder()
            .setTitle("Open My Money")
            .setSubtitle("Fingerprint, face or phone PIN")
            .setAllowedAuthenticators(BIOMETRIC_WEAK or DEVICE_CREDENTIAL)
            .build()
        prompt.authenticate(info)
    }

    private fun makePrompt() {
        prompt = BiometricPrompt(this, ContextCompat.getMainExecutor(this),
            object : BiometricPrompt.AuthenticationCallback() {
                override fun onAuthenticationSucceeded(result: BiometricPrompt.AuthenticationResult) {
                    prompting = false
                    unlocked = true
                    stoppedAt = 0
                    lockView.visibility = View.GONE
                    showPage()
                    pendingImport?.let { pendingImport = null; confirmImport(it) }
                }

                override fun onAuthenticationError(errorCode: Int, errString: CharSequence) {
                    prompting = false
                    lockText.text = "Locked. Tap Unlock to try again."
                }
            })
    }

    private fun showPage() {
        // A private build can carry the page inside the app (assets/page.html); an imported page wins.
        val html = store.read() ?: try {
            assets.open("page.html").bufferedReader().use { it.readText() }
        } catch (e: Exception) { null }
        if (html == null) {
            menuBtn.visibility = View.GONE
            val welcome = assets.open("welcome.html").bufferedReader().use { it.readText() }
            web.loadDataWithBaseURL(BASE_URL, welcome, "text/html", "utf-8", null)
        } else {
            menuBtn.visibility = View.VISIBLE
            web.loadDataWithBaseURL(BASE_URL, html, "text/html", "utf-8", null)
        }
        web.clearHistory()
        web.visibility = View.VISIBLE
    }

    private fun showMenu(anchor: View) {
        val m = PopupMenu(this, anchor)
        m.menu.add(0, 1, 0, "Update the page from a file")
        m.menu.add(0, 2, 1, "Lock now")
        m.menu.add(0, 3, 2, "Remove the page from this phone")
        m.setOnMenuItemClickListener {
            when (it.itemId) {
                1 -> pick()
                2 -> lock()
                3 -> AlertDialog.Builder(this)
                    .setTitle("Remove the page?")
                    .setMessage("Your money details will be deleted from this phone. You can import the file again later.")
                    .setPositiveButton("Remove") { _, _ -> store.clear(); showPage() }
                    .setNegativeButton("Cancel", null)
                    .show()
            }
            true
        }
        m.show()
    }

    private fun pick() {
        if (!unlocked) return
        pickFile.launch(arrayOf("text/html", "text/plain", "application/octet-stream", "*/*"))
    }

    private fun confirmImport(uri: Uri) {
        if (store.read() == null) { importFrom(uri); return }
        AlertDialog.Builder(this)
            .setTitle("Update the page?")
            .setMessage("Replace the page on this phone with the file you just shared?")
            .setPositiveButton("Update") { _, _ -> importFrom(uri) }
            .setNegativeButton("Cancel", null)
            .show()
    }

    private fun importFrom(uri: Uri) {
        val text = try {
            contentResolver.openInputStream(uri)?.use { s ->
                val bytes = s.readBytes()
                if (bytes.size > MAX_BYTES) null else String(bytes, Charsets.UTF_8)
            }
        } catch (e: Exception) { null }
        if (text == null || !text.contains("<html", ignoreCase = true)) {
            Toast.makeText(this, "That file isn't the money page. Pick the .html file.", Toast.LENGTH_LONG).show()
            return
        }
        store.write(text)
        Toast.makeText(this, "Money page saved on this phone, locked and encrypted.", Toast.LENGTH_LONG).show()
        showPage()
    }

    /** Lets the welcome screen's button open the file picker. */
    inner class Bridge {
        @JavascriptInterface
        fun pickFile() {
            runOnUiThread { pick() }
        }
    }

    companion object {
        private const val BASE_HOST = "mymoney.local"
        private const val BASE_URL = "https://$BASE_HOST/"
        private const val RELOCK_MS = 60_000L
        private const val MAX_BYTES = 10 * 1024 * 1024
    }
}
