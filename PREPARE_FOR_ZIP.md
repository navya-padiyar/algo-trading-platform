# 📦 Prepare Project for Zipping

## Safe Cleanup Steps

### Step 1: Delete Documentation Files

**Double-click:** `CLEANUP_DOCS.bat`

This will delete ONLY documentation .md files, keeping:
- ✅ README.md (main project readme)
- ✅ backend/README.md
- ✅ backend/ARCHITECTURE.md
- ✅ All project code files
- ✅ All configuration files

### Step 2: Optional - Exclude Large Folders from Zip

When creating the zip, you can exclude:
- `node_modules/` (can be reinstalled with `npm install`)
- `venv/` (can be reinstalled with `pip install -r requirements.txt`)
- `backend/venv/` (same as above)
- `__pycache__/` (auto-generated)
- `.git/` (if using git)

### Step 3: Create Zip File

**Right-click project folder → Send to → Compressed (zipped) folder**

OR use PowerShell:
```powershell
Compress-Archive -Path "AlgoTrading_Project" -DestinationPath "AlgoTrading_Project.zip"
```

---

## What Gets Deleted

**Documentation files only:**
- All guide/instruction .md files
- Setup/troubleshooting guides
- Command reference files

**What stays:**
- All Python code (.py files)
- All TypeScript/React code
- All configuration files
- All data files (.csv, .json)
- All batch scripts (.bat files)
- Main README files

---

## After Zipping

To restore the project:
1. Extract the zip
2. Run `npm install` (reinstalls node_modules)
3. Run `pip install -r requirements.txt` (reinstalls Python packages)
4. Everything will work exactly as before!

---

**Your project code is safe!** 🛡️

