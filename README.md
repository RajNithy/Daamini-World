# Daamini World — Automatic GitHub Pages + APK Builder

## Steps (Zero Android Studio Needed!)
1. Create a new **Public** repository on GitHub (e.g., `daamini-world`).
2. Push or upload all files from this zip (make sure `.github/workflows/build-apk.yml` is included — if using GitHub web upload, create `.github/workflows/build-apk.yml` via **Add file -> Create new file** and paste its contents if your browser hides `.github`).
3. Go to **Settings -> Pages -> Build and deployment -> Source: GitHub Actions**.
4. Open the **Actions** tab -> click **Deploy Web & Build Daamini World APK** -> once green, scroll to **Artifacts** and download **`Daamini-World-APK`**!
5. Install the `.apk` on any Android phone. Every future time you update `web/index.html` and push to `main`, GitHub Pages updates automatically and all installed APKs get the new version automatically!
