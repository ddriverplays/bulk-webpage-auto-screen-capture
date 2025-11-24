# Webpage Auto Screen Capture

A Python application that automatically visits URLs from a text or CSV file and captures full-page screenshots with timestamped filenames.

## Features

- 📸 **Full-page screenshots** - Captures entire webpage, not just viewport
- 🤖 **Headless browser** - Uses Playwright with Chromium for reliable rendering
- 📝 **Flexible input** - Supports both plain text files and CSV files
- 🕐 **Timestamped filenames** - Format: `{domain}-{mm-dd-yy-hh-mm-ss}.{extension}`
- 🖼️ **Multiple formats** - Supports PNG (default) and JPG/JPEG
- 📊 **Progress logging** - Real-time console output with success/failure tracking
- ⚡ **Error handling** - Gracefully handles timeouts and invalid URLs

## Requirements

- Python 3.8 or higher
- Internet connection (for downloading Playwright browsers during installation)

## Installation

### Quick Install (Recommended)

Run the installation script to automatically set up everything:

```bash
chmod +x install.sh
./install.sh
```

This script will:
1. Create a Python virtual environment
2. Install all required dependencies
3. Download Playwright's Chromium browser
4. Set up the output directory

### Manual Installation

If you prefer to install manually:

```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Install Playwright browsers
playwright install chromium
```

## Usage

### Basic Usage

```bash
# Activate virtual environment (if not already activated)
source venv/bin/activate

# Capture screenshots from URLs in a text file
python screenshot_capture.py sample_urls.txt
```

### Command-Line Options

```bash
python screenshot_capture.py [input_file] [options]

Required:
  input_file              Path to text or CSV file containing URLs

Optional:
  --output, -o DIR        Output directory (default: screenshots)
  --format, -f FORMAT     Image format: png, jpg, jpeg (default: png)
  --timeout, -t MS        Page load timeout in milliseconds (default: 30000)
  --help, -h              Show help message
```

### Examples

**Capture screenshots as PNG (default):**
```bash
python screenshot_capture.py urls.txt
```

**Capture screenshots as JPG:**
```bash
python screenshot_capture.py urls.txt --format jpg
```

**Custom output directory:**
```bash
python screenshot_capture.py urls.txt --output ./my_screenshots
```

**Increase timeout for slow-loading pages:**
```bash
python screenshot_capture.py urls.txt --timeout 60000
```

## Input File Format

### Text File Format

Create a plain text file with one URL per line:

```
https://www.example.com
https://github.com
https://www.wikipedia.org
```

- Lines starting with `#` are treated as comments and ignored
- Empty lines are ignored
- URLs can include or omit `http://` or `https://` (defaults to `https://`)

### CSV File Format

Create a CSV file with URLs in the first column:

```csv
https://www.example.com,optional,other,columns
https://github.com,these,are,ignored
https://www.wikipedia.org
```

- Only the first column is read
- Additional columns are ignored
- Lines starting with `#` are treated as comments

## Output

Screenshots are saved with the following naming convention:

```
{domain}-{mm-dd-yy-hh-mm-ss}.{extension}
```

**Examples:**
- `example_com-11-24-25-14-30-45.png`
- `github_com-11-24-25-14-31-12.jpg`
- `wikipedia_org-11-24-25-14-31-38.png`

### Output Directory Structure

```
webpage-auto-screen-capture/
├── screenshots/              # Default output directory
│   ├── example_com-11-24-25-14-30-45.png
│   ├── github_com-11-24-25-14-31-12.png
│   └── wikipedia_org-11-24-25-14-31-38.png
├── screenshot_capture.py     # Main script
├── sample_urls.txt          # Sample input file
└── ...
```

## Troubleshooting

### "playwright: command not found"

Make sure you've activated the virtual environment:
```bash
source venv/bin/activate
```

### "Browser not found"

Install Playwright browsers:
```bash
playwright install chromium
```

### Timeout errors

Some websites take longer to load. Increase the timeout:
```bash
python screenshot_capture.py urls.txt --timeout 60000
```

### Permission denied when running install.sh

Make the script executable:
```bash
chmod +x install.sh
```

### Screenshots are incomplete

The script waits for the page to reach "networkidle" state and adds a 2-second delay. If pages still appear incomplete, you may need to modify the wait conditions in the code.

## How It Works

1. **Read URLs** - Parses the input file (text or CSV) and extracts URLs
2. **Launch Browser** - Starts a headless Chromium browser using Playwright
3. **Navigate** - Visits each URL and waits for the page to fully load
4. **Capture** - Takes a full-page screenshot (entire scrollable area)
5. **Save** - Saves the image with a timestamped filename
6. **Report** - Displays success/failure statistics

## Technical Details

- **Browser**: Chromium (via Playwright)
- **Viewport**: 1920x1080 (for consistent rendering)
- **Wait Strategy**: Waits for network idle + 2 second buffer
- **User Agent**: Modern desktop browser (to avoid mobile layouts)
- **Screenshot Type**: Full page (captures beyond viewport)

## License

MIT License - Feel free to use and modify as needed.

## Contributing

Contributions are welcome! Feel free to submit issues or pull requests.

## Author

Created with ❤️ for automated webpage screenshot capture.
