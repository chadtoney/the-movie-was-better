# GitHub Repository Setup Guide

Follow these steps to publish your project to GitHub.

## Prerequisites

- Git installed on your computer
- GitHub account (https://github.com)
- GitHub CLI (optional but recommended): https://cli.github.com/

## Method 1: Using GitHub CLI (Recommended)

### Step 1: Initialize Git Repository

```powershell
cd c:\Repos\the-movie-was-better
git init
git add .
git commit -m "Initial commit: Movies vs Books data collection tool"
```

### Step 2: Create GitHub Repository

```powershell
# Login to GitHub CLI (first time only)
gh auth login

# Create repository and push
gh repo create the-movie-was-better --public --source=. --remote=origin --push
```

That's it! Your repository is now live at:
`https://github.com/chadtoney/the-movie-was-better`

## Method 2: Using GitHub Web Interface

### Step 1: Create Repository on GitHub

1. Go to https://github.com/new
2. Repository name: `the-movie-was-better`
3. Description: "Compare movies vs their source books using IMDB, TMDb, and book rating APIs"
4. Choose **Public**
5. **DO NOT** initialize with README (we already have one)
6. Click **Create repository**

### Step 2: Push Your Code

```powershell
cd c:\Repos\the-movie-was-better

# Initialize git if not already done
git init

# Add all files
git add .

# Commit
git commit -m "Initial commit: Movies vs Books data collection tool"

# Add remote (replace 'chadtoney' with your username if different)
git remote add origin https://github.com/chadtoney/the-movie-was-better.git

# Rename branch to main (if needed)
git branch -M main

# Push to GitHub
git push -u origin main
```

## Step 3: Configure Repository Settings (Optional)

On GitHub, go to your repository settings:

### Add Topics/Tags
Settings → General → Topics:
- `python`
- `data-analysis`
- `power-bi`
- `movies`
- `books`
- `api`
- `data-collection`
- `imdb`
- `visualization`

### Enable Issues and Discussions
Settings → General:
- ✅ Issues
- ✅ Discussions (optional, for Q&A)

### Add Repository Description
"🎬📚 Python tool to collect and compare movie vs book data from IMDB, TMDb, and Google Books APIs. Export to CSV for Power BI visualization."

### Set Social Preview Image (Optional)
Settings → General → Social preview:
- Upload a custom image or let GitHub auto-generate one

## Step 4: Create GitHub Pages (Optional)

If you want to host documentation:

1. Settings → Pages
2. Source: Deploy from a branch
3. Branch: main / docs folder
4. Save

## Step 5: Verify Everything

1. Visit: `https://github.com/chadtoney/the-movie-was-better`
2. Check that all files are present
3. Verify README displays correctly
4. Test that clone works: `git clone https://github.com/chadtoney/the-movie-was-better.git`

## Updating Your Repository

After making changes:

```powershell
git add .
git commit -m "Description of changes"
git push
```

## Protecting Your API Keys

**IMPORTANT**: The `.env` file is already in `.gitignore`, so your API keys will NOT be pushed to GitHub. Always verify this before pushing:

```powershell
# Check what will be committed
git status

# Make sure .env is not listed
```

## Adding a GitHub Badge

Add this to your personal profile or other repos:

```markdown
[![Movies vs Books](https://img.shields.io/badge/Project-Movies%20vs%20Books-blue)](https://github.com/chadtoney/the-movie-was-better)
```

## Useful Git Commands

```powershell
# Check repository status
git status

# View commit history
git log --oneline

# Create a new branch for development
git checkout -b feature/new-feature

# Switch back to main
git checkout main

# Pull latest changes
git pull origin main

# View remote URL
git remote -v
```

## Next Steps

1. ⭐ Star your own repo (why not?)
2. Share it on social media
3. Add it to your GitHub profile README
4. Consider adding a GitHub Actions workflow for automated testing
5. Create releases when you hit major milestones

---

**Congratulations! Your project is now open source! 🎉**
