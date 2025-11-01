# Setup and Execution Guide

## Quick Start (5 minutes)

### 1. Prerequisites
Make sure you have Python 3.8 or higher installed:
```bash
python --version
```

### 2. Setup Commands

Run these commands in your terminal:

```bash
# Navigate to the project directory
cd property-automation

# Create a virtual environment (recommended)
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On Mac/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 3. Configuration (Optional)

If you have an OpenAI API key:
```bash
# Copy the example env file
cp .env.example .env

# Edit .env and add your API key
# OPENAI_API_KEY=sk-your-actual-key-here
```

**Note:** The script works WITHOUT an API key using fallback descriptions!

### 4. Run the Automation

```bash
python main.py
```

## What Happens When You Run It

1. **Downloads 6 property images** from free stock photo sources
2. **Processes each image**:
   - Resizes to 1080x1080 (Instagram/Facebook optimal)
   - Enhances brightness, contrast, sharpness
   - Compresses to reduce file size
3. **Generates descriptions**:
   - Uses AI if API key is available
   - Uses smart fallback descriptions otherwise
4. **Prepares social media posts**:
   - Creates ready-to-post content
   - Adds relevant hashtags
   - Saves all data to JSON

## Output Structure

After running, you'll have:

```
property-automation/
├── images/
│   ├── raw/                  # 6 downloaded images
│   │   ├── property_1.jpg
│   │   ├── property_2.jpg
│   │   └── ...
│   └── processed/            # 6 optimized images
│       ├── property_1.jpg
│       ├── property_2.jpg
│       └── ...
└── output/
    └── social_posts.json     # All post data
```

## Viewing Results

### Check Processed Images
```bash
# On Mac/Linux
open images/processed/

# On Windows
explorer images\processed\
```

### Check Post Data
```bash
# View the JSON file
cat output/social_posts.json

# Or open in a text editor
```

## Example Output

The `social_posts.json` will contain:
```json
[
  {
    "post_id": 1,
    "image_path": "images/processed/property_1.jpg",
    "image_filename": "property_1.jpg",
    "caption": "Modern 3-bedroom house with stunning architecture...\n\n#realestate #property #dreamhome",
    "description": "Modern 3-bedroom house with stunning architecture...",
    "hashtags": ["#realestate", "#property", "#dreamhome", ...],
    "platform": "Instagram/Facebook",
    "status": "ready_to_post",
    "created_at": "2025-11-01T10:30:00"
  },
  ...
]
```

## Troubleshooting

### Issue: "No module named 'PIL'"
```bash
pip install Pillow
```

### Issue: "Connection timeout"
- Check your internet connection
- The script may need to retry downloading images

### Issue: Images not downloading
- The free image URLs may occasionally change
- You can manually add your own images to `images/raw/` folder

## Customization Tips

### Use Your Own Images
1. Place JPG images in `images/raw/` folder
2. Comment out the download step in `main.py`
3. Run the script

### Change Image Size
Edit `src/image_processor.py`:
```python
self.target_size = (1200, 1200)  # Change from 1080x1080
```

### Add More Hashtags
Edit `src/social_media_prep.py`:
```python
self.hashtags = [
    "#realestate", "#property", "#yourtag", ...
]
```

## Testing Individual Components

You can test each module separately:

```bash
# Test image collection only
python src/image_collector.py

# Test image processing only
python src/image_processor.py

# Test description generation only
python src/description_generator.py

# Test social media prep only
python src/social_media_prep.py
```

## Assignment Checklist

- ✅ Collects 5-6 property images from the internet
- ✅ Processes and cleans images (resize, enhance, compress)
- ✅ Generates AI-powered descriptions for each image
- ✅ Prepares content for social media posting
- ✅ Simple, modular, and well-documented code
- ✅ Works with or without API key

## Need Help?

Check the main README.md for more details about the architecture and approach.
