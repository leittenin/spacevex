#!/usr/bin/env python3
"""Ajusta o projeto Android gerado pelo Capacitor: tela cheia, paisagem, tela sempre ligada e ícones."""
import re, pathlib
root = pathlib.Path("android/app/src/main")
man = root / "AndroidManifest.xml"
t = man.read_text()
if "screenOrientation" not in t:
    t = t.replace("<activity", '<activity\n            android:screenOrientation="sensorLandscape"', 1)
man.write_text(t)
st = root / "res/values/styles.xml"
x = st.read_text()
extra = ('    <item name="android:windowFullscreen">true</item>\n'
         '    <item name="android:windowLayoutInDisplayCutoutMode">shortEdges</item>\n')
def add(m):
    body = m.group(0)
    return body if "windowFullscreen" in body else body.replace("</style>", extra + "</style>")
x = re.sub(r'<style name="AppTheme\.NoActionBar[^"]*"[^>]*>.*?</style>', add, x, flags=re.S)
st.write_text(x)
java = next(root.glob("java/**/MainActivity.java"))
pkg = re.search(r"package ([\w.]+);", java.read_text()).group(1)
java.write_text(f"""package {pkg};

import android.os.Bundle;
import android.view.WindowManager;
import androidx.core.view.WindowCompat;
import androidx.core.view.WindowInsetsCompat;
import androidx.core.view.WindowInsetsControllerCompat;
import com.getcapacitor.BridgeActivity;

public class MainActivity extends BridgeActivity {{
    @Override
    public void onCreate(Bundle savedInstanceState) {{
        super.onCreate(savedInstanceState);
        getWindow().addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);
        immersive();
    }}

    @Override
    public void onWindowFocusChanged(boolean hasFocus) {{
        super.onWindowFocusChanged(hasFocus);
        if (hasFocus) immersive();
    }}

    private void immersive() {{
        WindowCompat.setDecorFitsSystemWindows(getWindow(), false);
        WindowInsetsControllerCompat c = new WindowInsetsControllerCompat(getWindow(), getWindow().getDecorView());
        c.hide(WindowInsetsCompat.Type.systemBars());
        c.setSystemBarsBehavior(WindowInsetsControllerCompat.BEHAVIOR_SHOW_TRANSIENT_BARS_BY_SWIPE);
    }}
}}
""")
print("Android ajustado:", pkg)
