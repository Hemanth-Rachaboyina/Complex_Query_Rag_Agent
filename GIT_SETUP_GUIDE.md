# Git Setup and GitHub Push Instructions

## 📋 Overview

This guide will help you initialize Git, commit your project files, and push to your GitHub repository.

---

## ✅ Prerequisites

### 1. Install Git (if not already installed)

**Download Git for Windows:**
- Visit: https://git-scm.com/download/win
- Download and run the installer
- Use default settings during installation
- Restart your terminal/PowerShell after installation

**Verify Installation:**
```powershell
git --version
```

---

## 🚀 Step-by-Step Instructions

### Step 1: Open PowerShell/Terminal

Navigate to your project directory:
```powershell
cd E:\Projects\Deep_Thinking_rag_agent
```

### Step 2: Configure Git (First Time Only)

Set your Git username and email:
```powershell
git config --global user.name "Hemanth-Rachaboyina"
git config --global user.email "your-email@example.com"
```

### Step 3: Initialize Git Repository

```powershell
git init
```

### Step 4: Add Remote Repository

```powershell
git remote add origin https://github.com/Hemanth-Rachaboyina/Complex_Query_Rag_Agent.git
```

### Step 5: Stage All Files

```powershell
git add .
```

This will stage:
- ✅ README.md (newly created)
- ✅ .gitignore (newly created)
- ✅ All project source files
- ❌ Files excluded by .gitignore (data/, __pycache__, .env, etc.)

### Step 6: Create Initial Commit

```powershell
git commit -m "Initial commit: Deep Thinking RAG Agent with comprehensive README"
```

### Step 7: Set Main Branch

```powershell
git branch -M main
```

### Step 8: Push to GitHub

```powershell
git push -u origin main
```

**Note:** If the repository already has content, you may need to force push:
```powershell
git push -u origin main --force
```

⚠️ **Warning:** Force push will overwrite the remote repository. Only use if you're sure!

---

## 🔐 Authentication

### Option 1: Personal Access Token (Recommended)

1. Go to GitHub Settings → Developer settings → Personal access tokens → Tokens (classic)
2. Generate new token with `repo` scope
3. When prompted for password during push, use the token instead

### Option 2: GitHub CLI

```powershell
# Install GitHub CLI
winget install --id GitHub.cli

# Authenticate
gh auth login
```

---

## 📝 Subsequent Updates

After the initial push, to update your repository:

```powershell
# Stage changes
git add .

# Commit with a descriptive message
git commit -m "Your commit message here"

# Push to GitHub
git push
```

---

## 🔍 Verify Your Push

After pushing, visit:
https://github.com/Hemanth-Rachaboyina/Complex_Query_Rag_Agent

You should see:
- ✅ Beautiful README.md displayed on the main page
- ✅ All project files and folders
- ✅ .gitignore properly excluding sensitive/unnecessary files

---

## 🛠️ Common Issues

### Issue: "git: command not found"
**Solution:** Install Git from https://git-scm.com/download/win and restart terminal

### Issue: "Permission denied (publickey)"
**Solution:** Use HTTPS instead of SSH, or set up SSH keys:
```powershell
ssh-keygen -t ed25519 -C "your-email@example.com"
```

### Issue: "Repository not found"
**Solution:** Verify the repository URL and your GitHub permissions

### Issue: "Updates were rejected"
**Solution:** Pull first, then push:
```powershell
git pull origin main --rebase
git push origin main
```

---

## 📚 Additional Resources

- [Git Documentation](https://git-scm.com/doc)
- [GitHub Guides](https://guides.github.com/)
- [Git Cheat Sheet](https://education.github.com/git-cheat-sheet-education.pdf)

---

**Created by:** Deep Thinking RAG Agent Setup Assistant
**Date:** 2026-01-03
