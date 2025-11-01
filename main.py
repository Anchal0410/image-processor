"""
Property Image Automation - Main Script
Orchestrates the entire workflow from image collection to social media prep
"""

import os
import sys
from pathlib import Path

# Add src directory to path
sys.path.insert(0, str(Path(__file__).parent / 'src'))

from image_collector import ImageCollector
from image_processor import ImageProcessor
from description_generator import DescriptionGenerator
from social_media_prep import SocialMediaPrep

def print_header():
    """Print a nice header"""
    print("\n" + "="*60)
    print("🏠 PROPERTY IMAGE AUTOMATION WORKFLOW")
    print("="*60 + "\n")

def print_summary(posts):
    """Print workflow summary"""
    print("\n" + "="*60)
    print("📊 WORKFLOW SUMMARY")
    print("="*60)
    print(f"✅ Images collected: {len(posts)}")
    print(f"✅ Images processed: {len(posts)}")
    print(f"✅ Descriptions generated: {len(posts)}")
    print(f"✅ Social posts prepared: {len(posts)}")
    print("\n📁 Output Files:")
    print(f"  - Processed images: images/processed/")
    print(f"  - Social posts data: output/social_posts.json")
    print("="*60 + "\n")

def main():
    """Main workflow execution"""
    try:
        print_header()
        
        # Step 1: Collect Images
        print("STEP 1: Image Collection")
        print("-" * 60)
        collector = ImageCollector()
        raw_images = collector.download_images()
        
        if not raw_images:
            print("❌ No images collected. Exiting.")
            return
        
        # Step 2: Process Images
        print("STEP 2: Image Processing")
        print("-" * 60)
        processor = ImageProcessor()
        processed_images = processor.process_all_images(raw_images)
        
        if not processed_images:
            print("❌ No images processed. Exiting.")
            return
        
        # Step 3: Generate Descriptions
        print("STEP 3: Description Generation")
        print("-" * 60)
        # Try to load API key from environment
        api_key = os.getenv('OPENAI_API_KEY')
        generator = DescriptionGenerator(api_key=api_key)
        descriptions = generator.generate_descriptions(processed_images)
        
        # Step 4: Prepare Social Media Posts
        print("STEP 4: Social Media Preparation")
        print("-" * 60)
        social_prep = SocialMediaPrep()
        posts = social_prep.prepare_all_posts(descriptions)
        
        # Display preview
        social_prep.display_preview(posts)
        
        # Print summary
        print_summary(posts)
        
        print("🎉 Workflow completed successfully!")
        print("\nNext steps:")
        print("  1. Review processed images in 'images/processed/'")
        print("  2. Review post data in 'output/social_posts.json'")
        print("  3. Use the posts for your social media campaigns!")
        print()
        
    except KeyboardInterrupt:
        print("\n\n⚠️  Workflow interrupted by user.")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    main()
