# 🚀 Quick Start: Push to GitHub

## Prerequisites Check
- [ ] Git installed? Run: `git --version`
- [ ] GitHub account ready?
- [ ] Repository URL: https://github.com/Hemanth-Rachaboyina/Complex_Query_Rag_Agent.git

---

## ⚡ Quick Commands (Copy & Paste)

Open PowerShell in project directory and run these commands one by one:

```powershell
# 1. Configure Git (first time only)
git config --global user.name "Hemanth-Rachaboyina"
git config --global user.email "your-email@example.com"

# 2. Initialize repository
git init

# 3. Add remote
git remote add origin https://github.com/Hemanth-Rachaboyina/Complex_Query_Rag_Agent.git

# 4. Stage all files
git add .

# 5. Commit
git commit -m "Initial commit: Deep Thinking RAG Agent with comprehensive README"

# 6. Set branch to main
git branch -M main

# 7. Push to GitHub
git push -u origin main
```

---

## 📦 What's Being Pushed?

✅ **Included:**
- README.md (comprehensive documentation)
- .gitignore (Git configuration)
- All source code (agents/, core/, graph/, tools/)
- Configuration files (config.py, requirements.txt)
- Main entry point (main.py)
- Jupyter notebook (deepRAG.ipynb)

❌ **Excluded (by .gitignore):**
- .env (API keys - NEVER commit this!)
- __pycache__/ (Python cache)
- data/ (downloaded documents)
- vector_store/ (database files)
- venv/ (virtual environment)

---

## 🔐 Authentication

When prompted for password, use a **Personal Access Token**:

1. Go to: https://github.com/settings/tokens
2. Generate new token (classic)
3. Select `repo` scope
4. Copy the token
5. Use it as password when pushing

---

## ✅ Verification

After pushing, check:
- Visit: https://github.com/Hemanth-Rachaboyina/Complex_Query_Rag_Agent
- You should see the beautiful README displayed
- All files should be visible

---

## 🆘 Need Help?

See detailed instructions in: `GIT_SETUP_GUIDE.md`

---

**Status:** ✅ README.md created | ✅ .gitignore created | ⏳ Waiting for Git push
