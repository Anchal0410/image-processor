"""
Image Processor Module
Handles image cleaning, resizing, compression, and enhancement
"""

from PIL import Image, ImageEnhance
from pathlib import Path
import os

class ImageProcessor:
    def __init__(self, input_dir="images/raw", output_dir="images/processed"):
        self.input_dir = Path(input_dir)
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        
        # Target dimensions for social media (Instagram/Facebook optimal)
        self.target_size = (1080, 1080)
        self.quality = 85  # JPEG quality (1-100)
    
    def process_image(self, image_path):
        """Process a single image: resize, enhance, compress"""
        try:
            # Open image
            img = Image.open(image_path)
            
            # Convert to RGB if necessary (remove alpha channel)
            if img.mode in ('RGBA', 'LA', 'P'):
                background = Image.new('RGB', img.size, (255, 255, 255))
                if img.mode == 'P':
                    img = img.convert('RGBA')
                background.paste(img, mask=img.split()[-1] if img.mode == 'RGBA' else None)
                img = background
            
            # Resize while maintaining aspect ratio (crop to square)
            img = self._resize_and_crop(img, self.target_size)
            
            # Enhance image quality
            img = self._enhance_image(img)
            
            # Save processed image
            output_filename = Path(image_path).name
            output_path = self.output_dir / output_filename
            
            img.save(output_path, 'JPEG', quality=self.quality, optimize=True)
            
            return str(output_path)
            
        except Exception as e:
            print(f"  ✗ Error processing {image_path}: {e}")
            return None
    
    def _resize_and_crop(self, img, size):
        """Resize and crop image to target size (center crop)"""
        # Calculate aspect ratios
        img_ratio = img.width / img.height
        target_ratio = size[0] / size[1]
        
        if img_ratio > target_ratio:
            # Image is wider, crop width
            new_width = int(img.height * target_ratio)
            left = (img.width - new_width) // 2
            img = img.crop((left, 0, left + new_width, img.height))
        else:
            # Image is taller, crop height
            new_height = int(img.width / target_ratio)
            top = (img.height - new_height) // 2
            img = img.crop((0, top, img.width, top + new_height))
        
        # Resize to target size
        img = img.resize(size, Image.Resampling.LANCZOS)
        return img
    
    def _enhance_image(self, img):
        """Enhance image brightness, contrast, and sharpness"""
        # Slight brightness enhancement
        enhancer = ImageEnhance.Brightness(img)
        img = enhancer.enhance(1.1)
        
        # Slight contrast enhancement
        enhancer = ImageEnhance.Contrast(img)
        img = enhancer.enhance(1.1)
        
        # Sharpness enhancement
        enhancer = ImageEnhance.Sharpness(img)
        img = enhancer.enhance(1.2)
        
        return img
    
    def process_all_images(self, image_files):
        """Process all images in the input directory"""
        processed_files = []
        
        print("🔧 Processing and cleaning images...")
        
        for image_path in image_files:
            if os.path.exists(image_path):
                processed_path = self.process_image(image_path)
                if processed_path:
                    processed_files.append(processed_path)
                    
                    # Get file sizes for comparison
                    original_size = os.path.getsize(image_path) / 1024  # KB
                    processed_size = os.path.getsize(processed_path) / 1024  # KB
                    
                    print(f"  ✓ Processed: {Path(image_path).name}")
                    print(f"    Size: {original_size:.1f}KB → {processed_size:.1f}KB")
        
        print(f"\n✅ Successfully processed {len(processed_files)} images\n")
        return processed_files

if __name__ == "__main__":
    processor = ImageProcessor()
    # Test with images in raw folder
    raw_images = list(Path("images/raw").glob("*.jpg"))
    processor.process_all_images([str(img) for img in raw_images])
