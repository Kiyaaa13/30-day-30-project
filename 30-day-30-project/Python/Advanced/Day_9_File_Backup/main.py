# Day 9: File Backup Automation - main.py

import os
import shutil
import zipfile
from datetime import datetime

def create_backup(source_dir, backup_dir="./backups"):
    """Create backup of directory as ZIP file"""
    
    if not os.path.exists(source_dir):
        print(f"❌ Source directory not found: {source_dir}")
        return False
    
    os.makedirs(backup_dir, exist_ok=True)
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_name = f"backup_{timestamp}.zip"
    backup_path = os.path.join(backup_dir, backup_name)
    
    try:
        shutil.make_archive(backup_path.replace('.zip', ''), 'zip', source_dir)
        file_size = os.path.getsize(backup_path) / (1024 * 1024)
        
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
    
    for backup in sorted(backups, reverse=True):
        path = os.path.join(backup_dir, backup)
        size = os.path.getsize(path) / (1024 * 1024)
        print(f"📦 {backup} ({size:.2f} MB)")


def restore_backup(backup_file, restore_dir="."):
    """Restore from backup"""
    
    try:
        with zipfile.ZipFile(backup_file, 'r') as zip_ref:
            zip_ref.extractall(restore_dir)
        print(f"✅ Restored from {os.path.basename(backup_file)}")
        return True
    except Exception as e:
        print(f"❌ Restore failed: {e}")
        return False


def main():
    print("=" * 50)
    print("   🔄 FILE BACKUP AUTOMATION 🔄")
    print("=" * 50)
    print("\nOptions:")
    print("1. Create backup")
    print("2. List backups")
    print("0. Exit")
    
    choice = input("\nChoice: ").strip()
    
    if choice == "1":
        source = input("Enter directory to backup: ").strip()
        create_backup(source)
    
    elif choice == "2":
        list_backups()
    
    else:
        print("Goodbye!")


if __name__ == "__main__":
    main()
