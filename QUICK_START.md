# 🚀 QUICK REFERENCE CARD

## Installation (One-Time Setup)

```bash
cd property-automation
pip install -r requirements.txt
```

## Running the Project

### Easiest Way
```bash
# Mac/Linux
./run.sh

# Windows
run.bat
```

### Manual Way
```bash
python main.py
```

## What Gets Created

```
images/processed/     → 6 optimized property images (1080x1080)
output/social_posts.json → All post data with descriptions
```

## Optional: Add OpenAI API Key

1. Copy `.env.example` to `.env`
2. Add your API key: `OPENAI_API_KEY=sk-your-key`
3. Run again for AI-generated descriptions

**Note:** Works perfectly WITHOUT API key using smart fallback!

## Project Files Explained

| File | Purpose |
|------|---------|
| `main.py` | Runs the complete workflow |
| `src/image_collector.py` | Downloads property images |
| `src/image_processor.py` | Cleans and optimizes images |
| `src/description_generator.py` | Creates AI descriptions |
| `src/social_media_prep.py` | Formats social posts |
| `requirements.txt` | Python dependencies |
| `SUBMISSION.md` | Assignment submission doc |

## Requirements Met ✅

1. ✅ Collects 6 property images from internet
2. ✅ Processes images (resize, enhance, compress)
3. ✅ Generates AI descriptions for each
4. ✅ Prepares social media content (JSON output)

## Troubleshooting

**Issue:** Module not found  
**Fix:** Run `pip install -r requirements.txt`

**Issue:** Can't download images  
**Fix:** Check internet connection, images download from Unsplash

**Issue:** Want to use own images  
**Fix:** Place JPG files in `images/raw/` folder

## Tech Stack

- Python 3.8+
- Pillow (Image Processing)
- OpenAI API (Optional)
- Requests (Downloads)

## Total Time: ~30 seconds per run

## Output Sample

```json
{
  "post_id": 1,
  "image_filename": "property_1.jpg",
  "caption": "Modern 3-bedroom house...\n\n#realestate #property",
  "platform": "Instagram/Facebook",
  "status": "ready_to_post"
}
```

---

**Need Help?** See `SETUP_GUIDE.md` for detailed instructions!
