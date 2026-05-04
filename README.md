# Python Automation Scripts

A collection of production-ready Python automation scripts for file management, email automation, and document processing.

## 📋 Project Overview

This project demonstrates practical automation using Python. It includes three main automation scripts that solve real-world problems: organizing files by type, sending automated emails, and merging/splitting PDF documents.

## ✨ Features

### 1. File Organizer
- Automatically sorts files into categorized folders
- Supports 8+ file categories (Images, Documents, Videos, Audio, Archives, Code, Data, Executables)
- Dry-run mode to preview changes before executing
- Command-line interface with flexible options
- Statistics and logging

### 2. Email Sender
- Send single or bulk emails using SMTP
- Support for plain text and HTML emails
- File attachments
- Environment variable management for credentials
- Error handling for authentication failures
- Bulk email mode with recipient lists

### 3. PDF Merger
- Merge multiple PDFs into a single document
- Split PDFs into multiple files
- Get PDF information (pages, size, metadata)
- Customizable split options
- Command-line interface with subcommands

## 🛠 Tech Stack

- **Python 3.10+**
- **os, shutil, pathlib** - File system operations
- **smtplib, email** - Email sending via SMTP
- **pypdf** - PDF manipulation
- **python-dotenv** - Environment variable management
- **schedule** - Task scheduling (optional)

## 📁 Folder Structure

```
python-automation-scripts/
├── src/                          # Automation scripts
│   ├── file_organizer.py         # File organization by type
│   ├── email_sender.py           # Email automation
│   └── pdf_merger.py             # PDF merge/split operations
├── test_files/                   # Test files for demonstrations
├── organized_files/              # Output from file organizer
├── .gitignore                    # Git ignore rules
├── requirements.txt              # Python dependencies
├── .env.example                  # Environment variables template
└── README.md                     # This file
```

## 🚀 Setup Instructions

### Prerequisites

- Python 3.10 or higher
- pip (Python package manager)

### Installation

1. Clone the repository:
```bash
git clone https://github.com/Anusha0501/python-automation-scripts.git
cd python-automation-scripts
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Create environment file (for email script):
```bash
cp .env.example .env
```

4. Edit `.env` with your email credentials:
```bash
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_ADDRESS=your_email@gmail.com
EMAIL_PASSWORD=your_app_password
```

**Note:** For Gmail, use an App Password instead of your regular password. Enable 2FA and generate App Password at: https://myaccount.google.com/apppasswords

## 📖 Usage

### 1. File Organizer

**Organize files in a directory:**
```bash
python3 src/file_organizer.py --source test_files --target organized_files
```

**Preview changes without moving files (dry-run):**
```bash
python3 src/file_organizer.py --source test_files --target organized_files --dry-run
```

**Create test files for demonstration:**
```bash
python3 src/file_organizer.py --create-test
```

**Custom source and target directories:**
```bash
python3 src/file_organizer.py --source ~/Downloads --target ~/OrganizedFiles
```

**Supported file categories:**
- Images: .jpg, .jpeg, .png, .gif, .bmp, .svg, .webp
- Documents: .pdf, .doc, .docx, .txt, .rtf, .odt, .xls, .xlsx, .ppt, .pptx
- Videos: .mp4, .avi, .mkv, .mov, .wmv, .flv, .webm
- Audio: .mp3, .wav, .flac, .aac, .ogg, .wma
- Archives: .zip, .rar, .7z, .tar, .gz, .bz2
- Code: .py, .js, .html, .css, .java, .cpp, .c, .php, .rb, .go
- Data: .json, .xml, .csv, .sql, .db
- Executables: .exe, .msi, .app, .dmg, .deb, .rpm

### 2. Email Sender

**Send a single email:**
```bash
python3 src/email_sender.py --to recipient@example.com --subject "Hello" --body "Test message"
```

**Send email with HTML body:**
```bash
python3 src/email_sender.py --to recipient@example.com --subject "Newsletter" --body "Plain text" --html "<h1>HTML Content</h1>"
```

**Send email with attachment:**
```bash
python3 src/email_sender.py --to recipient@example.com --subject "Report" --body "Please find attached" --attachment report.pdf
```

**Send bulk emails:**
```bash
# Create recipients.txt with one email per line
echo "user1@example.com" > recipients.txt
echo "user2@example.com" >> recipients.txt

python3 src/email_sender.py --bulk --recipients-file recipients.txt --subject "Update" --body "Bulk message"
```

**Custom SMTP configuration:**
Edit `.env` file with your SMTP settings:
```bash
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_ADDRESS=your_email@gmail.com
EMAIL_PASSWORD=your_app_password
```

### 3. PDF Merger

**Merge multiple PDFs:**
```bash
python3 src/pdf_merger.py merge --input file1.pdf file2.pdf file3.pdf --output merged.pdf
```

**Merge and remove source files:**
```bash
python3 src/pdf_merger.py merge --input file1.pdf file2.pdf --output merged.pdf --remove-source
```

**Split a PDF (one page per file):**
```bash
python3 src/pdf_merger.py split --input large.pdf --output-dir split_pdfs --pages 1
```

**Split a PDF (multiple pages per file):**
```bash
python3 src/pdf_merger.py split --input large.pdf --output-dir split_pdfs --pages 5
```

**Get PDF information:**
```bash
python3 src/pdf_merger.py info --file document.pdf
```

## 📊 Example Output

### File Organizer
```
============================================================
ORGANIZING FILES
============================================================
📁 Source: test_files
📁 Target: organized_files
============================================================

✅ Moved: document.pdf → Documents/
✅ Moved: image.jpg → Images/
✅ Moved: video.mp4 → Videos/

============================================================
SUMMARY:
============================================================
📊 Total files processed: 8
   Archives: 1 files
   Audio: 1 files
   Code: 1 files
   Data: 1 files
   Documents: 1 files
   Images: 1 files
   Other: 1 files
   Videos: 1 files
============================================================
```

### Email Sender
```
============================================================
EMAIL SENDER
============================================================
📧 SMTP Host: smtp.gmail.com
📧 SMTP Port: 587
📧 From: your_email@gmail.com
============================================================

✅ Email sent successfully to recipient@example.com
```

### PDF Merger
```
============================================================
PDF MERGER
============================================================
📄 Input files: 3
   1. chapter1.pdf (245.3 KB)
   2. chapter2.pdf (312.7 KB)
   3. chapter3.pdf (198.1 KB)
📄 Output file: complete_book.pdf
============================================================

[1/3] Processing: chapter1.pdf
   ✅ Added 15 pages
[2/3] Processing: chapter2.pdf
   ✅ Added 20 pages
[3/3] Processing: chapter3.pdf
   ✅ Added 12 pages

✅ Successfully merged 3 PDFs into complete_book.pdf
📊 Total pages: 47
📦 Output size: 756.1 KB
============================================================
```

## 🎓 Key Concepts Learned

1. **File System Operations**: `os`, `shutil`, `pathlib` modules
2. **Path Handling**: Cross-platform path manipulation
3. **SMTP Protocol**: Email sending via SMTP with TLS
4. **Environment Variables**: Secure credential management
5. **PDF Manipulation**: Reading, merging, and splitting PDFs
6. **Command-Line Interfaces**: argparse for CLIs
7. **Error Handling**: Robust exception handling
8. **Logging**: User feedback and statistics

## 🚀 Future Improvements

- [ ] Add file renaming patterns (date-based, sequential)
- [ ] Implement email templates with Jinja2
- [ ] Add PDF compression functionality
- [ ] Support for more file formats (images, documents)
- [ ] Web dashboard for monitoring automation tasks
- [ ] Database logging of automation history
- [ ] Scheduling with cron/systemd integration
- [ ] Add unit tests
- [ ] Docker containerization
- [ ] Configuration file support (YAML/JSON)

## 📝 Notes

- **File Organizer**: Always use `--dry-run` first to preview changes
- **Email Sender**: Use App Passwords for Gmail, not regular passwords
- **PDF Merger**: Large PDFs may take time to process
- Always backup important files before running automation scripts
- Test scripts on sample data before using on important files

## 🤝 Contributing

This is a learning project. Feel free to fork and enhance it!

## 📄 License

This project is for educational purposes.

## 👤 Author

Anusha - Python Developer Student

---

**Automate Everything! 🤖**
