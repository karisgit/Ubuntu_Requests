# Week-6-assignment
# 🖼️ Secure Image Downloader

A robust and secure Python-based command-line tool for downloading images from the web with built-in safety checks and duplicate prevention.

## ✨ Features

- **Safe Filename Handling**: Automatically generates safe filenames and prevents directory traversal
- **File Type Validation**: Only allows downloading of common image formats (JPG, PNG, GIF, WebP)
- **Size Limits**: Configurable maximum file size (default: 10MB)
- **Duplicate Prevention**: Skips already downloaded files
- **SSL Verification**: Ensures secure connections
- **Progress Tracking**: Shows download progress and summary
- **Error Handling**: Comprehensive error messages for various failure scenarios
- **Rate Limiting**: Built-in delays between downloads to be respectful to servers

## 🚀 Installation

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd <repository-directory>
   ```

2. Install the required dependencies:
   ```bash
   pip install requests pillow
   ```

## 🛠️ Usage

1. Run the script:
   ```bash
   python MyImage_downloader.py
   ```

2. When prompted, enter one or more image URLs separated by spaces or commas.

3. The script will download the images to a `Fetched_Images` directory in the current working directory.

### Example
```
$ python MyImage_downloader.py
Welcome to the Secure Image Downloader
A tool for safely downloading images from the web

Please enter image URLs (separate multiple URLs with commas or spaces):
https://example.com/image1.jpg https://example.com/image2.png

Processing 2 URLs...

[1/2] Downloading: https://example.com/image1.jpg -> image_1.jpg
✓ Successfully downloaded: image_1.jpg

[2/2] Downloading: https://example.com/image2.png -> image_2.png
✓ Successfully downloaded: image_2.png

==================================================
Download Summary:
✓ Successfully downloaded: 2 image(s)
⏩ Skipped duplicates: 0
✗ Failed to download: 0 image(s)
```

## 🔒 Security Features

- **File Validation**: Verifies downloaded files are valid images
- **Size Verification**: Checks file size before and during download
- **SSL/TLS**: Enforces secure connections
- **Input Sanitization**: Prevents path traversal and injection attacks
- **Content-Type Verification**: Ensures only image files are downloaded

## 📁 Directory Structure

```
.
├── MyImage_downloader.py  # Main script
├── README.md              # This file
└── Fetched_Images/        # Directory where downloaded images are stored
```

## ⚙️ Configuration

You can modify the following constants in the script to customize behavior:

- `MAX_FILE_SIZE`: Maximum allowed file size in bytes (default: 10MB)
- `ALLOWED_EXTENSIONS`: Set of allowed file extensions
- `ALLOWED_MIME_TYPES`: Set of allowed MIME types



---

Made with ❤️ by [Denis Kariuki]