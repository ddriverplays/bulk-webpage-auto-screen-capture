#!/usr/bin/env python3
"""
Webpage Auto Screen Capture Tool

Automatically visits URLs from a text or CSV file and captures full-page screenshots
with timestamped filenames.
"""

import argparse
import csv
import logging
import sys
from datetime import datetime
from pathlib import Path
from urllib.parse import urlparse

from playwright.sync_api import sync_playwright, TimeoutError as PlaywrightTimeoutError


# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)
logger = logging.getLogger(__name__)


def read_urls_from_file(file_path):
    """
    Read URLs from a text or CSV file.
    
    Args:
        file_path (Path): Path to the input file
        
    Returns:
        list: List of URLs
    """
    urls = []
    file_path = Path(file_path)
    
    if not file_path.exists():
        logger.error(f"File not found: {file_path}")
        return urls
    
    try:
        # Try to read as CSV first
        with open(file_path, 'r', encoding='utf-8') as f:
            # Check if it's a CSV by looking at the first line
            first_line = f.readline().strip()
            f.seek(0)
            
            if ',' in first_line:
                # CSV file - read first column
                reader = csv.reader(f)
                for row in reader:
                    if row and row[0].strip():
                        url = row[0].strip()
                        if url and not url.startswith('#'):  # Skip comments
                            urls.append(url)
            else:
                # Plain text file - one URL per line
                for line in f:
                    url = line.strip()
                    if url and not url.startswith('#'):  # Skip comments and empty lines
                        urls.append(url)
        
        logger.info(f"Loaded {len(urls)} URLs from {file_path}")
        
    except Exception as e:
        logger.error(f"Error reading file {file_path}: {e}")
    
    return urls


def extract_domain_name(url):
    """
    Extract domain name from URL for use in filename.
    
    Args:
        url (str): Full URL
        
    Returns:
        str: Domain name (e.g., 'example.com')
    """
    try:
        parsed = urlparse(url)
        domain = parsed.netloc or parsed.path
        # Remove 'www.' prefix if present
        if domain.startswith('www.'):
            domain = domain[4:]
        # Replace dots and special characters with underscores for filename safety
        domain = domain.replace('.', '_').replace(':', '_')
        return domain if domain else 'unknown'
    except Exception as e:
        logger.warning(f"Error parsing URL {url}: {e}")
        return 'unknown'


def generate_filename(url, image_format='png'):
    """
    Generate filename with format: {domain}-{mm-dd-yy-hh-mm-ss}.{extension}
    
    Args:
        url (str): URL being captured
        image_format (str): Image format (png or jpg)
        
    Returns:
        str: Generated filename
    """
    domain = extract_domain_name(url)
    timestamp = datetime.now().strftime('%m-%d-%y-%H-%M-%S')
    return f"{domain}-{timestamp}.{image_format}"


def capture_screenshot(url, output_dir, image_format='png', timeout=30000):
    """
    Capture full-page screenshot of a URL using Playwright.
    
    Args:
        url (str): URL to capture
        output_dir (Path): Directory to save screenshot
        image_format (str): Image format (png or jpg)
        timeout (int): Page load timeout in milliseconds
        
    Returns:
        bool: True if successful, False otherwise
    """
    # Ensure URL has a scheme
    if not url.startswith(('http://', 'https://')):
        url = 'https://' + url
    
    filename = generate_filename(url, image_format)
    output_path = output_dir / filename
    
    try:
        with sync_playwright() as p:
            # Launch browser in headless mode
            browser = p.chromium.launch(headless=True)
            context = browser.new_context(
                viewport={'width': 1920, 'height': 1080},
                user_agent='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
            )
            page = context.new_page()
            
            logger.info(f"Navigating to: {url}")
            
            # Navigate to URL with timeout
            page.goto(url, wait_until='networkidle', timeout=timeout)
            
            # Wait a bit for any dynamic content to load
            page.wait_for_timeout(2000)
            
            # Capture full-page screenshot
            logger.info(f"Capturing screenshot: {filename}")
            page.screenshot(
                path=str(output_path),
                full_page=True,
                type=image_format
            )
            
            browser.close()
            
        logger.info(f"✓ Successfully saved: {output_path}")
        return True
        
    except PlaywrightTimeoutError:
        logger.error(f"✗ Timeout loading {url}")
        return False
    except Exception as e:
        logger.error(f"✗ Error capturing {url}: {e}")
        return False


def main():
    """Main entry point for the application."""
    parser = argparse.ArgumentParser(
        description='Automatically capture full-page screenshots from a list of URLs',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s urls.txt
  %(prog)s urls.csv --format jpg
  %(prog)s urls.txt --output ./screenshots --format png
        """
    )
    
    parser.add_argument(
        'input_file',
        help='Path to text or CSV file containing URLs (one per line)'
    )
    parser.add_argument(
        '--output', '-o',
        default='screenshots',
        help='Output directory for screenshots (default: screenshots)'
    )
    parser.add_argument(
        '--format', '-f',
        choices=['png', 'jpg', 'jpeg'],
        default='png',
        help='Image format (default: png)'
    )
    parser.add_argument(
        '--timeout', '-t',
        type=int,
        default=30000,
        help='Page load timeout in milliseconds (default: 30000)'
    )
    
    args = parser.parse_args()
    
    # Normalize format
    image_format = 'jpeg' if args.format in ['jpg', 'jpeg'] else 'png'
    
    # Create output directory
    output_dir = Path(args.output)
    output_dir.mkdir(parents=True, exist_ok=True)
    logger.info(f"Output directory: {output_dir.absolute()}")
    
    # Read URLs from file
    urls = read_urls_from_file(args.input_file)
    
    if not urls:
        logger.error("No URLs found in input file")
        sys.exit(1)
    
    # Process each URL
    logger.info(f"Starting capture of {len(urls)} URLs...")
    logger.info("-" * 60)
    
    successful = 0
    failed = 0
    
    for i, url in enumerate(urls, 1):
        logger.info(f"[{i}/{len(urls)}] Processing: {url}")
        
        if capture_screenshot(url, output_dir, image_format, args.timeout):
            successful += 1
        else:
            failed += 1
        
        logger.info("-" * 60)
    
    # Summary
    logger.info("=" * 60)
    logger.info(f"Capture complete!")
    logger.info(f"  Successful: {successful}")
    logger.info(f"  Failed: {failed}")
    logger.info(f"  Total: {len(urls)}")
    logger.info(f"  Output: {output_dir.absolute()}")
    logger.info("=" * 60)


if __name__ == '__main__':
    main()
