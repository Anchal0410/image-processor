# 📊 Visual Workflow Diagram

## Overall Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                     PROPERTY IMAGE AUTOMATION                │
│                          main.py                             │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
        ┌─────────────────────────────────────────┐
        │    STEP 1: IMAGE COLLECTION             │
        │    (image_collector.py)                 │
        │                                          │
        │  • Downloads 6 property images          │
        │  • Source: Unsplash (free stock)        │
        │  • Output: images/raw/*.jpg             │
        └─────────────────────────────────────────┘
                              │
                              ▼
        ┌─────────────────────────────────────────┐
        │    STEP 2: IMAGE PROCESSING             │
        │    (image_processor.py)                 │
        │                                          │
        │  • Resize to 1080x1080 (square)         │
        │  • Enhance (brightness/contrast)        │
        │  • Compress (reduce file size)          │
        │  • Output: images/processed/*.jpg       │
        └─────────────────────────────────────────┘
                              │
                              ▼
        ┌─────────────────────────────────────────┐
        │    STEP 3: DESCRIPTION GENERATION       │
        │    (description_generator.py)           │
        │                                          │
        │  • AI: OpenAI GPT-4 Vision              │
        │  • Fallback: Curated descriptions       │
        │  • Output: 2-3 sentence property desc   │
        └─────────────────────────────────────────┘
                              │
                              ▼
        ┌─────────────────────────────────────────┐
        │    STEP 4: SOCIAL MEDIA PREP            │
        │    (social_media_prep.py)               │
        │                                          │
        │  • Combine image + description          │
        │  • Add hashtags (#realestate)           │
        │  • Format for Instagram/Facebook        │
        │  • Output: output/social_posts.json     │
        └─────────────────────────────────────────┘
                              │
                              ▼
                    ┌─────────────────┐
                    │  READY TO POST! │
                    └─────────────────┘
```

## Data Flow

```
Internet (Unsplash)
    │
    │ HTTP GET requests
    ▼
┌─────────────────┐
│  Raw Images     │  property_1.jpg, property_2.jpg, etc.
│  images/raw/    │  Original size, unprocessed
└─────────────────┘
    │
    │ PIL Processing (resize, enhance, compress)
    ▼
┌─────────────────┐
│ Processed Images│  1080x1080, optimized
│ images/proc/    │  30-50% smaller file size
└─────────────────┘
    │
    │ AI Analysis (GPT-4 Vision) or Fallback
    ▼
┌─────────────────┐
│  Descriptions   │  "Modern 3-bedroom house with..."
│  (in memory)    │  2-3 sentences each
└─────────────────┘
    │
    │ Format + Add Metadata
    ▼
┌─────────────────┐
│  Social Posts   │  JSON with captions, hashtags, metadata
│  output/*.json  │  Ready for scheduling tools
└─────────────────┘
```

## Module Interactions

```
main.py
   │
   ├─► ImageCollector
   │      └─► requests.get()
   │          └─► Unsplash API
   │
   ├─► ImageProcessor
   │      └─► PIL/Pillow
   │          ├─► Image.open()
   │          ├─► Image.resize()
   │          └─► ImageEnhance
   │
   ├─► DescriptionGenerator
   │      ├─► OpenAI API (if available)
   │      │      └─► GPT-4 Vision
   │      └─► Fallback (curated descriptions)
   │
   └─► SocialMediaPrep
          └─► JSON export
              └─► social_posts.json
```

## File Structure Tree

```
property-automation/
│
├── 📄 main.py                 (Orchestrator - runs everything)
│
├── 📁 src/                    (Source code modules)
│   ├── image_collector.py     (Step 1: Download)
│   ├── image_processor.py     (Step 2: Process)
│   ├── description_generator.py (Step 3: AI)
│   └── social_media_prep.py   (Step 4: Format)
│
├── 📁 images/                 (Image storage)
│   ├── raw/                   (Downloaded originals)
│   └── processed/             (Optimized output)
│
├── 📁 output/                 (Final results)
│   └── social_posts.json      (Post data)
│
├── 📄 requirements.txt        (Python packages)
├── 📄 .env.example            (API config template)
│
├── 📘 README.md               (Overview)
├── 📘 SETUP_GUIDE.md          (Instructions)
├── 📘 APPROACH.md             (Technical details)
├── 📘 SUBMISSION.md           (Assignment submission)
└── 📘 QUICK_START.md          (Quick reference)
```

## Technology Stack Diagram

```
┌─────────────────────────────────────────────┐
│           Application Layer                  │
│         (Python 3.8+ Scripts)               │
└─────────────────────────────────────────────┘
                    │
        ┌───────────┼───────────┐
        │           │           │
        ▼           ▼           ▼
┌─────────────┐ ┌────────┐ ┌─────────┐
│  Pillow     │ │OpenAI  │ │Requests │
│  (Images)   │ │  API   │ │  (HTTP) │
└─────────────┘ └────────┘ └─────────┘
        │           │           │
        └───────────┼───────────┘
                    │
        ┌───────────┴───────────┐
        │                       │
        ▼                       ▼
┌─────────────┐         ┌─────────────┐
│File System  │         │  Internet   │
│ (Local)     │         │ (Unsplash)  │
└─────────────┘         └─────────────┘
```

## Execution Timeline

```
Time    Module                      Action
─────────────────────────────────────────────────
0s      main.py                     Start workflow
        
1s      ImageCollector             Initialize
2-8s    ImageCollector             Download 6 images
        
9s      ImageProcessor             Initialize
10-12s  ImageProcessor             Process all images
        
13s     DescriptionGenerator       Initialize
14-25s  DescriptionGenerator       Generate 6 descriptions
        (or 14-15s with fallback)
        
26s     SocialMediaPrep            Format posts
27s     SocialMediaPrep            Save JSON
        
28s     main.py                    Display summary
        
Total: ~28-30 seconds
```

## Success Criteria Flow

```
                    Start
                      │
                      ▼
            ┌─────────────────┐
            │ Images Downloaded│ → 6 images in raw/
            └─────────────────┘
                      │
                      ▼
            ┌─────────────────┐
            │Images Processed │ → 6 images in processed/
            └─────────────────┘
                      │
                      ▼
            ┌─────────────────┐
            │Descriptions Made│ → 6 descriptions generated
            └─────────────────┘
                      │
                      ▼
            ┌─────────────────┐
            │  Posts Prepared │ → JSON file created
            └─────────────────┘
                      │
                      ▼
                  ✅ Success!
```

---

## Legend

📄 - Python script  
📁 - Directory  
📘 - Documentation  
│ - Connection/Flow  
▼ - Next step  
→ - Result/Output  
