# Favicon Instructions

To add a logo that appears on the browser tab, place your favicon file(s) in this directory.

## Required File
- **favicon.ico** - The main favicon file (recommended: 16x16 or 32x32 pixels)

## Optional Files (for better browser/device support)
- **favicon-32x32.png** - PNG format, 32x32 pixels
- **favicon-16x16.png** - PNG format, 16x16 pixels  
- **apple-touch-icon.png** - For iOS devices, 180x180 pixels

## How to Create a Favicon

1. **Online Favicon Generators:**
   - https://favicon.io/ - Free favicon generator
   - https://realfavicongenerator.net/ - Comprehensive favicon generator
   - https://www.favicon-generator.org/ - Simple favicon generator

2. **From an Image:**
   - Use any of the above tools to convert your logo/image to favicon format
   - Upload your image and download the generated favicon files
   - Place the files in this `static/images/` directory

3. **Quick Start:**
   - At minimum, just add a file named `favicon.ico` to this directory
   - The favicon will automatically appear in browser tabs

## File Structure
```
static/
  images/
    favicon.ico          (required)
    favicon-32x32.png    (optional)
    favicon-16x16.png    (optional)
    apple-touch-icon.png (optional)
```

