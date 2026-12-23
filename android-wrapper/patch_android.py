from pathlib import Path
import re, shutil

# 1. Lock sensorLandscape in AndroidManifest.xml
manifest = Path("android/app/src/main/AndroidManifest.xml")
m_txt = manifest.read_text(encoding="utf-8")
if "android:screenOrientation" in m_txt:
    m_txt = re.sub(r'android:screenOrientation="[^"]+"', 'android:screenOrientation="sensorLandscape"', m_txt)
else:
    m_txt = re.sub(
        r'(<activity\b[^>]*MainActivity[^>]*)',
        r'\1\n            android:screenOrientation="sensorLandscape"',
        m_txt,
        count=1,
    )
manifest.write_text(m_txt, encoding="utf-8")
print("Patched AndroidManifest.xml OK")

# 2. Patch styles.xml for instant fullscreen launch + notch shortEdges
styles = Path("android/app/src/main/res/values/styles.xml")
if styles.exists():
    s_txt = styles.read_text(encoding="utf-8")
    if "windowFullscreen" not in s_txt:
        fs_items = (
            '        <item name="android:windowFullscreen">true</item>\n'
            '        <item name="android:windowLayoutInDisplayCutoutMode">shortEdges</item>\n'
            '        <item name="android:windowBackground">#0d2b45</item>\n'
        )
        s_txt = s_txt.replace("</style>", fs_items + "    </style>")
        styles.write_text(s_txt, encoding="utf-8")
        print("Patched styles.xml OK")

# 3. Replace MainActivity.java with forced Sensor Landscape + Sticky Immersive Fullscreen
java_files = list(Path("android/app/src/main/java").rglob("MainActivity.java"))
assert java_files, "MainActivity.java not found!"
ma = java_files[0]
pkg_line = [l for l in ma.read_text(encoding="utf-8").splitlines() if l.strip().startswith("package ")][0]

ma_code = f"""{pkg_line}

import android.content.pm.ActivityInfo;
import android.os.Build;
import android.os.Bundle;
import android.view.View;
import android.view.WindowManager;
import androidx.core.view.WindowCompat;
import androidx.core.view.WindowInsetsCompat;
import androidx.core.view.WindowInsetsControllerCompat;
import com.getcapacitor.BridgeActivity;

public class MainActivity extends BridgeActivity {{
    @Override
    protected void onCreate(Bundle savedInstanceState) {{
        setRequestedOrientation(ActivityInfo.SCREEN_ORIENTATION_SENSOR_LANDSCAPE);
        super.onCreate(savedInstanceState);
        applyImmersiveFullscreen();
    }}

    @Override
    public void onResume() {{
        super.onResume();
        setRequestedOrientation(ActivityInfo.SCREEN_ORIENTATION_SENSOR_LANDSCAPE);
        applyImmersiveFullscreen();
    }}

    @Override
    public void onWindowFocusChanged(boolean hasFocus) {{
        super.onWindowFocusChanged(hasFocus);
        if (hasFocus) {{
            applyImmersiveFullscreen();
        }}
    }}

    private void applyImmersiveFullscreen() {{
        getWindow().addFlags(WindowManager.LayoutParams.FLAG_FULLSCREEN | WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.P) {{
            WindowManager.LayoutParams lp = getWindow().getAttributes();
            lp.layoutInDisplayCutoutMode = WindowManager.LayoutParams.LAYOUT_IN_DISPLAY_CUTOUT_MODE_SHORT_EDGES;
            getWindow().setAttributes(lp);
        }}
        WindowCompat.setDecorFitsSystemWindows(getWindow(), false);
        WindowInsetsControllerCompat controller = WindowCompat.getInsetsController(getWindow(), getWindow().getDecorView());
        if (controller != null) {{
            controller.setSystemBarsBehavior(WindowInsetsControllerCompat.BEHAVIOR_SHOW_TRANSIENT_BARS_BY_SWIPE);
            controller.hide(WindowInsetsCompat.Type.systemBars());
        }}
        View decorView = getWindow().getDecorView();
        decorView.setSystemUiVisibility(
            View.SYSTEM_UI_FLAG_IMMERSIVE_STICKY
            | View.SYSTEM_UI_FLAG_LAYOUT_STABLE
            | View.SYSTEM_UI_FLAG_LAYOUT_HIDE_NAVIGATION
            | View.SYSTEM_UI_FLAG_LAYOUT_FULLSCREEN
            | View.SYSTEM_UI_FLAG_HIDE_NAVIGATION
            | View.SYSTEM_UI_FLAG_FULLSCREEN
        );
    }}
}}
"""
ma.write_text(ma_code, encoding="utf-8")
print("Patched MainActivity.java OK:", ma)

# 4. Copy Daamini World app icon into mipmap folders
for d in Path("android/app/src/main/res").glob("mipmap-*"):
    if d.is_dir():
        for fname in ("ic_launcher.png", "ic_launcher_round.png", "ic_launcher_foreground.png"):
            shutil.copy2("../web/icon-512.png", d / fname)
print("Copied icons OK")from pathlib import Path
import re, shutil

# 1. Lock sensorLandscape in AndroidManifest.xml
manifest = Path("android/app/src/main/AndroidManifest.xml")
m_txt = manifest.read_text(encoding="utf-8")
if "android:screenOrientation" in m_txt:
    m_txt = re.sub(r'android:screenOrientation="[^"]+"', 'android:screenOrientation="sensorLandscape"', m_txt)
else:
    m_txt = re.sub(
        r'(<activity\b[^>]*MainActivity[^>]*)',
        r'\1\n            android:screenOrientation="sensorLandscape"',
        m_txt,
        count=1,
    )
manifest.write_text(m_txt, encoding="utf-8")
print("Patched AndroidManifest.xml OK")

# 2. Patch styles.xml for instant fullscreen launch + notch shortEdges
styles = Path("android/app/src/main/res/values/styles.xml")
if styles.exists():
    s_txt = styles.read_text(encoding="utf-8")
    if "windowFullscreen" not in s_txt:
        fs_items = (
            '        <item name="android:windowFullscreen">true</item>\n'
            '        <item name="android:windowLayoutInDisplayCutoutMode">shortEdges</item>\n'
            '        <item name="android:windowBackground">#0d2b45</item>\n'
        )
        s_txt = s_txt.replace("</style>", fs_items + "    </style>")
        styles.write_text(s_txt, encoding="utf-8")
        print("Patched styles.xml OK")

# 3. Replace MainActivity.java with forced Sensor Landscape + Sticky Immersive Fullscreen
java_files = list(Path("android/app/src/main/java").rglob("MainActivity.java"))
assert java_files, "MainActivity.java not found!"
ma = java_files[0]
pkg_line = [l for l in ma.read_text(encoding="utf-8").splitlines() if l.strip().startswith("package ")][0]

ma_code = f"""{pkg_line}

import android.content.pm.ActivityInfo;
import android.os.Build;
import android.os.Bundle;
import android.view.View;
import android.view.WindowManager;
import androidx.core.view.WindowCompat;
import androidx.core.view.WindowInsetsCompat;
import androidx.core.view.WindowInsetsControllerCompat;
import com.getcapacitor.BridgeActivity;

public class MainActivity extends BridgeActivity {{
    @Override
    protected void onCreate(Bundle savedInstanceState) {{
        setRequestedOrientation(ActivityInfo.SCREEN_ORIENTATION_SENSOR_LANDSCAPE);
        super.onCreate(savedInstanceState);
        applyImmersiveFullscreen();
    }}

    @Override
    public void onResume() {{
        super.onResume();
        setRequestedOrientation(ActivityInfo.SCREEN_ORIENTATION_SENSOR_LANDSCAPE);
        applyImmersiveFullscreen();
    }}

    @Override
    public void onWindowFocusChanged(boolean hasFocus) {{
        super.onWindowFocusChanged(hasFocus);
        if (hasFocus) {{
            applyImmersiveFullscreen();
        }}
    }}

    private void applyImmersiveFullscreen() {{
        getWindow().addFlags(WindowManager.LayoutParams.FLAG_FULLSCREEN | WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.P) {{
            WindowManager.LayoutParams lp = getWindow().getAttributes();
            lp.layoutInDisplayCutoutMode = WindowManager.LayoutParams.LAYOUT_IN_DISPLAY_CUTOUT_MODE_SHORT_EDGES;
            getWindow().setAttributes(lp);
        }}
        WindowCompat.setDecorFitsSystemWindows(getWindow(), false);
        WindowInsetsControllerCompat controller = WindowCompat.getInsetsController(getWindow(), getWindow().getDecorView());
        if (controller != null) {{
            controller.setSystemBarsBehavior(WindowInsetsControllerCompat.BEHAVIOR_SHOW_TRANSIENT_BARS_BY_SWIPE);
            controller.hide(WindowInsetsCompat.Type.systemBars());
        }}
        View decorView = getWindow().getDecorView();
        decorView.setSystemUiVisibility(
            View.SYSTEM_UI_FLAG_IMMERSIVE_STICKY
            | View.SYSTEM_UI_FLAG_LAYOUT_STABLE
            | View.SYSTEM_UI_FLAG_LAYOUT_HIDE_NAVIGATION
            | View.SYSTEM_UI_FLAG_LAYOUT_FULLSCREEN
            | View.SYSTEM_UI_FLAG_HIDE_NAVIGATION
            | View.SYSTEM_UI_FLAG_FULLSCREEN
        );
    }}
}}
"""
ma.write_text(ma_code, encoding="utf-8")
print("Patched MainActivity.java OK:", ma)

# 4. Copy Daamini World app icon into mipmap folders
for d in Path("android/app/src/main/res").glob("mipmap-*"):
    if d.is_dir():
        for fname in ("ic_launcher.png", "ic_launcher_round.png", "ic_launcher_foreground.png"):
            shutil.copy2("../web/icon-512.png", d / fname)
print("Copied icons OK")
