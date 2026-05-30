package com.gk.app;

import android.content.SharedPreferences;
import android.os.Bundle;
import android.webkit.JavascriptInterface;
import android.webkit.WebView;
import android.webkit.WebSettings;
import android.webkit.WebViewClient;
import androidx.appcompat.app.AppCompatActivity;

public class MainActivity extends AppCompatActivity {
    private WebView webView;
    private SharedPreferences prefs;

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_main);

        prefs = getSharedPreferences("GKApp", MODE_PRIVATE);

        webView = findViewById(R.id.webview);
        WebSettings webSettings = webView.getSettings();
        webSettings.setJavaScriptEnabled(true);
        webSettings.setDomStorageEnabled(true);
        webSettings.setBuiltInZoomControls(true);
        webSettings.setDisplayZoomControls(false);
        webSettings.setAllowFileAccess(true);

        webView.addJavascriptInterface(new WebAppInterface(), "Android");
        webView.setWebViewClient(new WebViewClient());
        webView.loadUrl("file:///android_asset/gk-2000-questions.html");
    }

    @Override
    public void onBackPressed() {
        if (webView.canGoBack()) {
            webView.goBack();
        } else {
            super.onBackPressed();
        }
    }

    @Override
    protected void onPause() {
        super.onPause();
        // Auto-save bookmark on exit
        webView.evaluateJavascript(
            "(function() { return window.pageYOffset || document.documentElement.scrollTop; })()",
            value -> {
                if (value != null && !value.equals("null") && !value.equals("0")) {
                    prefs.edit().putString("bookmark", value.replace("\"", "")).apply();
                }
            }
        );
    }

    public class WebAppInterface {
        @JavascriptInterface
        public void saveBookmark(String position) {
            prefs.edit().putString("bookmark", position).apply();
        }

        @JavascriptInterface
        public String getBookmark() {
            return prefs.getString("bookmark", "0");
        }

        @JavascriptInterface
        public void saveSetting(String key, String value) {
            prefs.edit().putString(key, value).apply();
        }

        @JavascriptInterface
        public String getSetting(String key) {
            return prefs.getString(key, "0");
        }
    }
}
