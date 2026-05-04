"""
File Organizer - Sort files by extension
This script organizes files in a directory into subfolders based on their file types.
"""

import os
import shutil
from pathlib import Path
from typing import Dict, List
import argparse


# File type categories
FILE_CATEGORIES = {
    'Images': ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.svg', '.webp'],
    'Documents': ['.pdf', '.doc', '.docx', '.txt', '.rtf', '.odt', '.xls', '.xlsx', '.ppt', '.pptx'],
    'Videos': ['.mp4', '.avi', '.mkv', '.mov', '.wmv', '.flv', '.webm'],
    'Audio': ['.mp3', '.wav', '.flac', '.aac', '.ogg', '.wma'],
    'Archives': ['.zip', '.rar', '.7z', '.tar', '.gz', '.bz2'],
    'Code': ['.py', '.js', '.html', '.css', '.java', '.cpp', '.c', '.php', '.rb', '.go'],
    'Data': ['.json', '.xml', '.csv', '.sql', '.db'],
    'Executables': ['.exe', '.msi', '.app', '.dmg', '.deb', '.rpm']
}


def get_file_category(file_extension: str) -> str:
    """
    Determine the category for a file based on its extension.
    
    Args:
        file_extension (str): File extension (e.g., '.pdf')
        
    Returns:
        str: Category name or 'Other' if not found
    """
    file_extension = file_extension.lower()
    
    for category, extensions in FILE_CATEGORIES.items():
        if file_extension in extensions:
            return category
    
    return 'Other'


def organize_files(source_dir: str, target_dir: str, dry_run: bool = False) -> Dict[str, int]:
    """
    Organize files from source directory into categorized subfolders in target directory.
    
    Args:
        source_dir (str): Source directory containing files to organize
        target_dir (str): Target directory for organized files
        dry_run (bool): If True, only show what would be done without actually moving files
        
    Returns:
        Dict[str, int]: Statistics of files moved per category
    """
    source_path = Path(source_dir).expanduser()
    target_path = Path(target_dir).expanduser()
    
    # Validate source directory
    if not source_path.exists():
        print(f"❌ Error: Source directory '{source_dir}' does not exist")
        return {}
    
    # Create target directory if it doesn't exist
    if not dry_run:
        target_path.mkdir(parents=True, exist_ok=True)
    
    statistics = {}
    files_processed = 0
    
    print(f"\n{'=' * 60}")
    print(f"{'DRY RUN - No files will be moved' if dry_run else 'ORGANIZING FILES'}")
    print(f"{'=' * 60}")
    print(f"📁 Source: {source_path}")
    print(f"📁 Target: {target_path}")
    print(f"{'=' * 60}\n")
    
    # Iterate through files in source directory
    for file_path in source_path.iterdir():
        # Skip directories and hidden files
        if file_path.is_dir() or file_path.name.startswith('.'):
            continue
        
        # Get file extension
        file_extension = file_path.suffix.lower()
        
        # Determine category
        category = get_file_category(file_extension)
        
        # Create category directory
        category_dir = target_path / category
        if not dry_run:
            category_dir.mkdir(parents=True, exist_ok=True)
        
        # Move file
        destination = category_dir / file_path.name
        
        if dry_run:
            print(f"📋 Would move: {file_path.name} → {category}/")
        else:
            try:
                shutil.move(str(file_path), str(destination))
                print(f"✅ Moved: {file_path.name} → {category}/")
            except Exception as e:
                print(f"❌ Error moving {file_path.name}: {e}")
                continue
        
        # Update statistics
        statistics[category] = statistics.get(category, 0) + 1
        files_processed += 1
    
    # Print summary
    print(f"\n{'=' * 60}")
    print("SUMMARY:")
    print(f"{'=' * 60}")
    print(f"📊 Total files processed: {files_processed}")
    
    for category, count in sorted(statistics.items()):
        print(f"   {category}: {count} files")
    
    if not statistics:
        print("   No files found to organize")
    
    print(f"{'=' * 60}\n")
    
    return statistics


def create_test_files(test_dir: str):
    """
    Create test files for demonstration.
    
    Args:
        test_dir (str): Directory to create test files in
    """
    test_path = Path(test_dir).expanduser()
    test_path.mkdir(parents=True, exist_ok=True)
    
    test_files = [
        'document.pdf',
        'image.jpg',
        'video.mp4',
        'audio.mp3',
        'archive.zip',
        'script.py',
        'data.json',
        'unknown.xyz'
    ]
    
    print(f"\nCreating test files in: {test_path}")
    for filename in test_files:
        file_path = test_path / filename
        file_path.touch()
        print(f"   ✅ Created: {filename}")
    
    print(f"\n✅ Test files created successfully!\n")


def main():
    """Main function with command-line interface."""
    parser = argparse.ArgumentParser(
        description='Organize files by extension into categorized folders'
    )
    parser.add_argument(
        '--source',
        type=str,
        default='test_files',
        help='Source directory containing files to organize'
    )
    parser.add_argument(
        '--target',
        type=str,
        default='organized_files',
        help='Target directory for organized files'
    )
    parser.add_argument(
        '--dry-run',
        action='store_true',
        help='Show what would be done without actually moving files'
    )
    parser.add_argument(
        '--create-test',
        action='store_true',
        help='Create test files in source directory'
    )
    
    args = parser.parse_args()
    
    # Create test files if requested
    if args.create_test:
        create_test_files(args.source)
    
    # Organize files
    organize_files(args.source, args.target, args.dry_run)


if __name__ == "__main__":
    main()
