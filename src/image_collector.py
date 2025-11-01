"""
Image Collector Module
Downloads sample property images from free stock photo sources
"""

import os
import requests
from pathlib import Path

class ImageCollector:
    def __init__(self, output_dir="images/raw"):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        
        # Sample property image URLs from free sources (Unsplash, Pexels)
        self.image_urls = [
            "https://images.unsplash.com/photo-1512917774080-9991f1c4c750?w=800",  # Modern house
            "https://images.unsplash.com/photo-1600596542815-ffad4c1539a9?w=800",  # Modern interior
            "https://images.unsplash.com/photo-1600607687939-ce8a6c25118c?w=800",  # Apartment building
            "https://images.unsplash.com/photo-1600607687644-c7171b42498f?w=800",  # Modern condo
            "https://images.unsplash.com/photo-1600585154340-be6161a56a0c?w=800",  # Living room
            "https://images.unsplash.com/photo-1600566753190-17f0baa2a6c3?w=800",  # Kitchen
        ]
    
    def download_images(self):
        """Download all sample property images"""
        downloaded_files = []
        
        print("📥 Collecting property images...")
        
        for idx, url in enumerate(self.image_urls, 1):
            try:
                response = requests.get(url, timeout=10)
                response.raise_for_status()
                
                filename = f"property_{idx}.jpg"
                filepath = self.output_dir / filename
                
                with open(filepath, 'wb') as f:
                    f.write(response.content)
                
                downloaded_files.append(str(filepath))
                print(f"  ✓ Downloaded: {filename}")
                
            except Exception as e:
                print(f"  ✗ Failed to download image {idx}: {e}")
        
        print(f"\n✅ Successfully collected {len(downloaded_files)} images\n")
        return downloaded_files

if __name__ == "__main__":
    collector = ImageCollector()
    collector.download_images()
