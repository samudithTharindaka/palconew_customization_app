# GitHub Setup Guide

## Current Status

✅ **Git repository initialized**  
✅ **All files committed** (5 commits)  
✅ **Remote configured**: git@github.com:samudithTharindaka/palconew_customization_app.git  
⏳ **Ready to push** (authentication needed)

## Files Ready for GitHub

- ✅ README.md (comprehensive documentation)
- ✅ setup.py (Python package configuration)
- ✅ pyproject.toml (Modern Python project config)
- ✅ requirements.txt (Dependencies: frappe)
- ✅ LICENSE (MIT License)
- ✅ .gitignore (Proper Python/Node ignores)
- ✅ ARCHITECTURE.md
- ✅ INSTALLATION_GUIDE.md
- ✅ EXCLUDED_FIELDS.md
- ✅ PROJECT_SUMMARY.md
- ✅ QUICK_START.md
- ✅ Test suite (28 tests)
- ✅ All source code

## Total: 33 custom fields across 9 doctypes

---

## Option 1: Push Using Personal Access Token (Recommended for WSL/Linux)

### Step 1: Create GitHub Personal Access Token

1. Go to: https://github.com/settings/tokens
2. Click "Generate new token" → "Generate new token (classic)"
3. Give it a name: `Frappe Bench`
4. Select scopes: `repo` (full control)
5. Click "Generate token"
6. **Copy the token** (you won't see it again!)

### Step 2: Push Using Token

```bash
cd /home/samudith/frappe-bench/apps/palconew_customization_app

# Use HTTPS with token
git remote set-url origin https://github.com/samudithTharindaka/palconew_customization_app.git

# Push (you'll be prompted for username and password)
# Username: samudithTharindaka
# Password: <paste your token here>
git push -u origin master
```

### Step 3: Store Credentials (Optional)

```bash
# Store credentials so you don't have to enter them every time
git config --global credential.helper store

# Then push (enter credentials once, they'll be saved)
git push -u origin master
```

---

## Option 2: Push Using SSH Key (Alternative)

### Step 1: Generate SSH Key (if you don't have one)

```bash
ssh-keygen -t ed25519 -C "your-email@example.com"
# Press Enter for default location
# Enter passphrase (optional)
```

### Step 2: Add SSH Key to GitHub

```bash
# Copy your public key
cat ~/.ssh/id_ed25519.pub
```

1. Go to: https://github.com/settings/keys
2. Click "New SSH key"
3. Paste your public key
4. Click "Add SSH key"

### Step 3: Test and Push

```bash
# Test connection
ssh -T git@github.com

# Should see: "Hi samudithTharindaka! You've successfully authenticated..."

# Push
cd /home/samudith/frappe-bench/apps/palconew_customization_app
git push -u origin master
```

---

## After Successful Push

### Verify on GitHub
Visit: https://github.com/samudithTharindaka/palconew_customization_app

You should see:
- README.md displayed on homepage
- All source files
- 5 commits in history

---

## Installing from GitHub (Frappe Cloud / Other Servers)

### Method 1: Direct Installation
```bash
bench get-app https://github.com/samudithTharindaka/palconew_customization_app.git
bench --site your-site install-app palconew_customization_app
bench --site your-site migrate
```

### Method 2: From Frappe Cloud Dashboard
1. Go to your site dashboard
2. Click "Install App"
3. Enter: `https://github.com/samudithTharindaka/palconew_customization_app`
4. Click Install

### Method 3: Add to apps.json for new deployments
```json
{
  "apps": [
    {
      "url": "https://github.com/samudithTharindaka/palconew_customization_app",
      "branch": "master"
    }
  ]
}
```

---

## Frappe Cloud Configuration

Your app is **100% compatible** with Frappe Cloud:

✅ **pyproject.toml** - Modern Python project metadata  
✅ **setup.py** - Fallback package configuration  
✅ **requirements.txt** - Only depends on `frappe`  
✅ **hooks.py** - Proper Frappe integration  
✅ **after_sync hook** - Automatic field creation  
✅ **No external dependencies** - Pure Frappe app  
✅ **Tested** - 28 passing tests  

---

## Quick Push Command (After Authentication Setup)

```bash
cd /home/samudith/frappe-bench/apps/palconew_customization_app
git push -u origin master
```

---

## Troubleshooting

### "Authentication failed"
- Verify token has `repo` scope
- Check username is correct: `samudithTharindaka`
- Make sure you're pasting the token, not your GitHub password

### "Permission denied (publickey)"
- SSH key not added to GitHub
- Run: `ssh -T git@github.com` to test

### "fatal: remote origin already exists"
- Run: `git remote set-url origin <new-url>`

---

## Next Steps After Push

1. ✅ Push to GitHub
2. 📝 Update README with installation instructions
3. 🏷️ Create a release/tag: `v0.0.1`
4. 🌐 Install on Frappe Cloud
5. ✅ Verify all 33 fields are created

---

**Need help?** The repository is ready. Just authenticate and run:
```bash
git push -u origin master
```



