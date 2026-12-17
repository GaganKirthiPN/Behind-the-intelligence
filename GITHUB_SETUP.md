# Publish this project to GitHub

## 1. Create the repository

The connected GitHub tools can commit files to an existing repository but do not expose repository creation. Create an empty **public** repository manually:

- Repository name: `behind-the-intelligence`
- Description: `A source-traceable research and engineering platform mapping the physical infrastructure behind artificial intelligence.`
- Initialize with README: **OFF** (this package already contains one)
- Add .gitignore: **None**
- License: **None** (the project uses an all-rights-reserved notice)

Create it under `GaganKirthiPN`.

## 2. Push from Windows PowerShell

Extract this ZIP, open PowerShell in the `behind-the-intelligence` folder, then run:

```powershell
git init
git branch -M main
git add .
git commit -m "Initial release: Behind the Intelligence research platform"
git remote add origin https://github.com/GaganKirthiPN/behind-the-intelligence.git
git push -u origin main
```

If Git asks you to authenticate, complete the browser sign-in prompt. Do not paste a personal access token into chat.

## 3. Run locally

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
streamlit run dashboard/app.py
```
