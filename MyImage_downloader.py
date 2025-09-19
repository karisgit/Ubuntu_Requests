import re
import time
from pathlib import Path
from urllib.parse import urlparse
import requests
import os

# Security settings
MAX_FILE_SIZE = 10 * 1024 * 1024  # 10MB
ALLOWED_EXTENSIONS = {'.jpg', '.jpeg', '.png', '.gif', '.webp'}
ALLOWED_MIME_TYPES = {'image/jpeg', 'image/png', 'image/gif', 'image/webp'}

def is_safe_filename(filename):
    """Check if the filename is safe to use."""
    if not filename:
        return False
    # Remove any directory components
    filename = os.path.basename(filename)
    # Check for valid characters
    return bool(re.match(r'^[\w\-_. ]+$', filename))

def get_safe_filename(url, index=None):
    """Generate a safe filename from URL or use index."""
    parsed = urlparse(url)
    filename = os.path.basename(parsed.path)
    
    # If no filename in URL or it's unsafe, generate one
    if not filename or not is_safe_filename(filename):
        ext = '.jpg'  # Default extension
        return f"image_{index or '0'}{ext}"
    
    # Clean the filename
    filename = "".join(c for c in filename if c.isalnum() or c in '._- ')
    return filename

def download_image(url, index=None, existing_filenames=None):
    """Download a single image with security checks and duplicate checking."""
    if existing_filenames is None:
        existing_filenames = set()
    try:
        # Get safe filename
        filename = get_safe_filename(url, index)
        filepath = os.path.join("Fetched_Images", filename)
        
        # Check if file already exists
        if filename in existing_filenames:
            print(f"⏩ Skipping {filename} - file already exists")
            return False

        # Head request to get file info before downloading
        head_response = requests.head(url, timeout=10, allow_redirects=True, verify=True)
        head_response.raise_for_status()
        
        # Check content type
        content_type = head_response.headers.get('content-type', '').lower()
        if not any(mime in content_type for mime in ALLOWED_MIME_TYPES):
            print(f"✗ Unsupported file type: {content_type}")
            return False
            
        # Check content length
        content_length = int(head_response.headers.get('content-length', 0))
        if content_length > MAX_FILE_SIZE:
            print(f"✗ File too large: {content_length} bytes")
            return False
            
        # Get safe filename
        filename = get_safe_filename(url, index)
        filepath = os.path.join("Fetched_Images", filename)
        
        # Download the file in chunks
        print(f"Downloading: {url} -> {filename}")
        response = requests.get(
            url,
            stream=True,
            timeout=30,
            verify=True  # Enable SSL verification
        )
        response.raise_for_status()
        
        # Check actual content type from the response
        content_type = response.headers.get('content-type', '').lower()
        if not any(mime in content_type for mime in ALLOWED_MIME_TYPES):
            print(f"✗ Actual content type doesn't match: {content_type}")
            return False
            
        # Write file in chunks to handle large files
        with open(filepath, 'wb') as f:
            for chunk in response.iter_content(chunk_size=8192):
                if chunk:  # Filter out keep-alive chunks
                    f.write(chunk)
                    # Check file size during download
                    if os.path.getsize(filepath) > MAX_FILE_SIZE:
                        os.remove(filepath)
                        print("✗ File exceeded maximum size during download")
                        return False
                        
        # Verify the file is actually an image
        try:
            from PIL import Image
            Image.open(filepath).verify()
        except ImportError:
            print("ℹ PIL not available, skipping image verification")
        except Exception as e:
            os.remove(filepath)
            print(f"✗ Downloaded file is not a valid image: {e}")
            return False
            
        print(f"✓ Successfully downloaded: {filename}")
        existing_filenames.add(filename)
        return True
        
    except requests.exceptions.SSLError:
        print("✗ SSL certificate verification failed")
    except requests.exceptions.TooManyRedirects:
        print("✗ Too many redirects")
    except requests.exceptions.Timeout:
        print("✗ Request timed out")
    except requests.exceptions.RequestException as e:
        print(f"✗ Download failed: {e}")
    except Exception as e:
        print(f"✗ An unexpected error occurred: {e}")
    return False

def main():
    print("Welcome to the Secure Image Downloader")
    print("A tool for safely downloading images from the web\n")
    
    # Get URLs from user
    urls_input = input("Please enter image URLs (separate multiple URLs with commas or spaces): ")
    
    # Split and clean URLs
    urls = [url.strip() for url in urls_input.replace(',', ' ').split() if url.strip()]
    
    if not urls:
        print("No valid URLs provided. Exiting...")
        return
        
    print(f"\nProcessing {len(urls)} URLs...\n")
    
    # Create directory/folder to store our images if it doesn't exist.
    os.makedirs("Fetched_Images", exist_ok=True)

    # Get list of existing files
    existing_filenames = set(os.listdir("Fetched_Images"))
    
    # Process each URL with rate limiting
    success_count = 0
    for i, url in enumerate(urls, 1):
        print(f"\n[{i}/{len(urls)}] ", end="")
        if download_image(url, i):
            success_count += 1
        # Add a small delay between downloads
        if i < len(urls):
            time.sleep(1)
    
    # Print summary
    print("\n" + "="*50)
    print(f"Download Summary:")
    print(f"✓ Successfully downloaded: {success_count} image(s)")
    print(f"⏩ Skipped duplicates: {len(urls) - success_count - (len(urls) - len(set(urls)))}")
    print(f"✗ Failed to download: {len(urls) - success_count} image(s)")

if __name__ == "__main__":
    main()
