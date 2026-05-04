"""
PDF Merger - Combine multiple PDF files into one
This script merges multiple PDF files into a single PDF document.
"""

import os
from pathlib import Path
from typing import List, Optional
import argparse
from pypdf import PdfReader, PdfWriter


def merge_pdfs(
    input_files: List[str],
    output_file: str,
    remove_source: bool = False
) -> bool:
    """
    Merge multiple PDF files into a single PDF.
    
    Args:
        input_files (List[str]): List of input PDF file paths
        output_file (str): Output PDF file path
        remove_source (bool): If True, delete source files after merging
        
    Returns:
        bool: True if merge successful, False otherwise
    """
    # Validate input files
    valid_files = []
    for file_path in input_files:
        path = Path(file_path)
        if not path.exists():
            print(f"⚠️  Warning: File not found: {file_path}")
            continue
        if path.suffix.lower() != '.pdf':
            print(f"⚠️  Warning: Not a PDF file: {file_path}")
            continue
        valid_files.append(path)
    
    if not valid_files:
        print("❌ Error: No valid PDF files to merge")
        return False
    
    if len(valid_files) == 1:
        print("⚠️  Warning: Only one PDF file provided. Nothing to merge.")
        return False
    
    print(f"\n{'=' * 60}")
    print("PDF MERGER")
    print(f"{'=' * 60}")
    print(f"📄 Input files: {len(valid_files)}")
    for i, file in enumerate(valid_files, 1):
        size = file.stat().st_size / 1024  # KB
        print(f"   {i}. {file.name} ({size:.1f} KB)")
    print(f"📄 Output file: {output_file}")
    print(f"{'=' * 60}\n")
    
    try:
        # Create PDF writer
        writer = PdfWriter()
        total_pages = 0
        
        # Add pages from each PDF
        for i, file_path in enumerate(valid_files, 1):
            print(f"[{i}/{len(valid_files)}] Processing: {file_path.name}")
            
            reader = PdfReader(str(file_path))
            
            for page_num, page in enumerate(reader.pages, 1):
                writer.add_page(page)
                total_pages += 1
            
            print(f"   ✅ Added {len(reader.pages)} pages")
        
        # Write merged PDF
        output_path = Path(output_file)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        
        with open(output_path, "wb") as output_pdf:
            writer.write(output_pdf)
        
        print(f"\n✅ Successfully merged {len(valid_files)} PDFs into {output_file}")
        print(f"📊 Total pages: {total_pages}")
        
        # Get output file size
        output_size = output_path.stat().st_size / 1024  # KB
        print(f"📦 Output size: {output_size:.1f} KB")
        
        # Remove source files if requested
        if remove_source:
            print(f"\n🗑️  Removing source files...")
            for file_path in valid_files:
                file_path.unlink()
                print(f"   ✅ Deleted: {file_path.name}")
        
        print(f"{'=' * 60}\n")
        return True
        
    except Exception as e:
        print(f"❌ Error merging PDFs: {e}")
        return False


def split_pdf(
    input_file: str,
    output_dir: str,
    pages_per_split: int = 1
) -> bool:
    """
    Split a PDF into multiple files.
    
    Args:
        input_file (str): Input PDF file path
        output_dir (str): Output directory for split files
        pages_per_split (int): Number of pages per output file
        
    Returns:
        bool: True if split successful, False otherwise
    """
    input_path = Path(input_file)
    
    if not input_path.exists():
        print(f"❌ Error: File not found: {input_file}")
        return False
    
    if input_path.suffix.lower() != '.pdf':
        print(f"❌ Error: Not a PDF file: {input_file}")
        return False
    
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)
    
    print(f"\n{'=' * 60}")
    print("PDF SPLITTER")
    print(f"{'=' * 60}")
    print(f"📄 Input file: {input_path.name}")
    print(f"📁 Output directory: {output_dir}")
    print(f"📊 Pages per split: {pages_per_split}")
    print(f"{'=' * 60}\n")
    
    try:
        reader = PdfReader(str(input_path))
        total_pages = len(reader.pages)
        total_splits = (total_pages + pages_per_split - 1) // pages_per_split
        
        print(f"📊 Total pages: {total_pages}")
        print(f"📊 Total output files: {total_splits}\n")
        
        for split_num in range(total_splits):
            writer = PdfWriter()
            
            start_page = split_num * pages_per_split
            end_page = min(start_page + pages_per_split, total_pages)
            
            for page_num in range(start_page, end_page):
                writer.add_page(reader.pages[page_num])
            
            output_filename = f"{input_path.stem}_part{split_num + 1}.pdf"
            output_file = output_path / output_filename
            
            with open(output_file, "wb") as output_pdf:
                writer.write(output_pdf)
            
            print(f"✅ Created: {output_filename} (pages {start_page + 1}-{end_page})")
        
        print(f"\n✅ Successfully split PDF into {total_splits} files")
        print(f"{'=' * 60}\n")
        return True
        
    except Exception as e:
        print(f"❌ Error splitting PDF: {e}")
        return False


def get_pdf_info(file_path: str) -> dict:
    """
    Get information about a PDF file.
    
    Args:
        file_path (str): PDF file path
        
    Returns:
        dict: PDF information
    """
    path = Path(file_path)
    
    if not path.exists():
        print(f"❌ Error: File not found: {file_path}")
        return {}
    
    if path.suffix.lower() != '.pdf':
        print(f"❌ Error: Not a PDF file: {file_path}")
        return {}
    
    try:
        reader = PdfReader(str(file_path))
        
        info = {
            'filename': path.name,
            'pages': len(reader.pages),
            'size_kb': path.stat().st_size / 1024,
            'metadata': reader.metadata
        }
        
        return info
        
    except Exception as e:
        print(f"❌ Error reading PDF: {e}")
        return {}


def main():
    """Main function with command-line interface."""
    parser = argparse.ArgumentParser(
        description='Merge or split PDF files'
    )
    
    subparsers = parser.add_subparsers(dest='command', help='Command to execute')
    
    # Merge command
    merge_parser = subparsers.add_parser('merge', help='Merge multiple PDFs')
    merge_parser.add_argument(
        '--input',
        nargs='+',
        required=True,
        help='Input PDF files (space-separated)'
    )
    merge_parser.add_argument(
        '--output',
        required=True,
        help='Output PDF file'
    )
    merge_parser.add_argument(
        '--remove-source',
        action='store_true',
        help='Remove source files after merging'
    )
    
    # Split command
    split_parser = subparsers.add_parser('split', help='Split a PDF')
    split_parser.add_argument(
        '--input',
        required=True,
        help='Input PDF file'
    )
    split_parser.add_argument(
        '--output-dir',
        default='split_pdfs',
        help='Output directory for split files'
    )
    split_parser.add_argument(
        '--pages',
        type=int,
        default=1,
        help='Pages per split file (default: 1)'
    )
    
    # Info command
    info_parser = subparsers.add_parser('info', help='Get PDF information')
    info_parser.add_argument(
        '--file',
        required=True,
        help='PDF file to analyze'
    )
    
    args = parser.parse_args()
    
    if args.command == 'merge':
        merge_pdfs(args.input, args.output, args.remove_source)
    
    elif args.command == 'split':
        split_pdf(args.input, args.output_dir, args.pages)
    
    elif args.command == 'info':
        info = get_pdf_info(args.file)
        if info:
            print(f"\n{'=' * 60}")
            print("PDF INFORMATION")
            print(f"{'=' * 60}")
            print(f"📄 Filename: {info['filename']}")
            print(f"📊 Pages: {info['pages']}")
            print(f"📦 Size: {info['size_kb']:.1f} KB")
            if info['metadata']:
                print(f"\n📋 Metadata:")
                for key, value in info['metadata'].items():
                    print(f"   {key}: {value}")
            print(f"{'=' * 60}\n")
    
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
