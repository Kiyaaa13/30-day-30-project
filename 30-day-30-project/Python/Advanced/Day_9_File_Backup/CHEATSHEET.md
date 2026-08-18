# Day 9: File Backup Automation - Code + Cheatsheet

## 📝 Code (main.py)

```python
import os
import shutil
import zipfile
from datetime import datetime

def create_backup(source_dir, backup_dir="./backups"):
    """Create backup of directory as ZIP file"""
    
    if not os.path.exists(source_dir):
        print(f"❌ Source directory not found: {source_dir}")
        return False
    
    # Create backup directory if not exists
    os.makedirs(backup_dir, exist_ok=True)
    
    # Generate backup filename with timestamp
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_name = f"backup_{timestamp}.zip"
    backup_path = os.path.join(backup_dir, backup_name)
    
    try:
        # Create zip file
        shutil.make_archive(backup_path.replace('.zip', ''), 'zip', source_dir)
        file_size = os.path.getsize(backup_path) / (1024 * 1024)  # MB
        
        print(f"✅ Backup created: {backup_name}")
        print(f"   Size: {file_size:.2f} MB")
        return True
    
    except Exception as e:
        print(f"❌ Backup failed: {e}")
        return False


def list_backups(backup_dir="./backups"):
    """List all backup files"""
    
    if not os.path.exists(backup_dir):
        print("No backups found")
        return
    
    backups = os.listdir(backup_dir)
    if not backups:
        print("No backups found")
        return
    
    print("\n" + "=" * 50)
    print("📋 AVAILABLE BACKUPS")
    print("=" * 50)
    
    for backup in sorted(backups):
        path = os.path.join(backup_dir, backup)
        size = os.path.getsize(path) / (1024 * 1024)
        print(f"📦 {backup} ({size:.2f} MB)")


def restore_backup(backup_file, restore_dir="."):
    """Restore from backup"""
    
    try:
        with zipfile.ZipFile(backup_file, 'r') as zip_ref:
            zip_ref.extractall(restore_dir)
        print(f"✅ Restored from {backup_file}")
        return True
    except Exception as e:
        print(f"❌ Restore failed: {e}")
        return False


def main():
    print("=" * 50)
    print("   🔄 FILE BACKUP AUTOMATION 🔄")
    print("=" * 50)
    
    source = input("Enter directory to backup: ").strip()
    
    if create_backup(source):
        list_backups()


if __name__ == "__main__":
    main()
```

---

## 🎯 Key Concepts

| Concept | What | Example |
|---------|------|---------|
| `shutil` | File operations | `shutil.make_archive()` |
| `zipfile` | Compress/extract | `zipfile.ZipFile()` |
| `os.path` | Path operations | `os.path.join()`, `os.path.exists()` |
| `datetime` | Timestamps | `datetime.now().strftime()` |
| `makedirs` | Create nested dirs | `os.makedirs(path, exist_ok=True)` |

---

## 📚 File Operations Reference

```python
import os, shutil, zipfile

# Directory operations
os.makedirs('path', exist_ok=True)
os.listdir('path')
os.path.exists('path')
os.path.getsize('path')

# File operations
shutil.copy('src', 'dst')
shutil.copytree('src_dir', 'dst_dir')
shutil.make_archive('name', 'zip', 'dir')

# Zip operations
zipfile.ZipFile('file.zip').extractall()
```

---

## 💡 Video Script (30 sec)

1. "Hari 9: Auto Backup Automation! 🔄" (2s)
2. [Demo: backup folder] (8s)
3. "shutil + zipfile untuk compress data" (15s)
4. [Show backup file created] (5s)
