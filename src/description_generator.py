"""
Description Generator Module
Generates property descriptions using AI (OpenAI GPT-4 Vision)
"""

import os
import base64
from pathlib import Path
try:
    from openai import OpenAI
    OPENAI_AVAILABLE = True
except ImportError:
    OPENAI_AVAILABLE = False

class DescriptionGenerator:
    def __init__(self, api_key=None):
        self.api_key = api_key or os.getenv('OPENAI_API_KEY')
        
        if self.api_key and OPENAI_AVAILABLE:
            self.client = OpenAI(api_key=self.api_key)
            self.use_ai = True
        else:
            self.use_ai = False
            print("⚠️  OpenAI API key not found. Using fallback descriptions.")
    
    def encode_image(self, image_path):
        """Encode image to base64 for API"""
        with open(image_path, "rb") as image_file:
            return base64.b64encode(image_file.read()).decode('utf-8')
    
    def generate_description(self, image_path):
        """Generate property description from image"""
        if self.use_ai:
            return self._generate_with_ai(image_path)
        else:
            return self._generate_fallback(image_path)
    
    def _generate_with_ai(self, image_path):
        """Generate description using OpenAI GPT-4 Vision"""
        try:
            base64_image = self.encode_image(image_path)
            
            response = self.client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {
                        "role": "user",
                        "content": [
                            {
                                "type": "text",
                                "text": "Analyze this property image and create a short, attractive real estate description (2-3 sentences). Focus on key features like style, rooms, view, or special amenities. Make it sound appealing for social media."
                            },
                            {
                                "type": "image_url",
                                "image_url": {
                                    "url": f"data:image/jpeg;base64,{base64_image}"
                                }
                            }
                        ]
                    }
                ],
                max_tokens=150
            )
            
            return response.choices[0].message.content.strip()
            
        except Exception as e:
            print(f"  ⚠️  AI generation failed: {e}")
            return self._generate_fallback(image_path)
    
    def _generate_fallback(self, image_path):
        """Generate generic description without AI"""
        # Create varied descriptions based on image number
        filename = Path(image_path).stem
        
        fallback_descriptions = {
            "property_1": "Modern 3-bedroom house with stunning architecture and spacious living areas. Perfect for families seeking contemporary comfort and style.",
            "property_2": "Luxurious condo featuring an open-concept design with premium finishes. This elegant space offers the perfect blend of sophistication and comfort.",
            "property_3": "Beautiful apartment building in a prime location. These well-appointed units feature modern amenities and excellent community facilities.",
            "property_4": "Stylish 2-bedroom condo with breathtaking city views. Experience urban living at its finest with top-tier amenities and contemporary design.",
            "property_5": "Spacious living room with natural lighting and modern decor. This inviting space is perfect for both relaxation and entertaining guests.",
            "property_6": "Gourmet kitchen with state-of-the-art appliances and sleek countertops. A chef's dream space designed for both functionality and style.",
        }
        
        return fallback_descriptions.get(
            filename,
            "Beautiful property with modern amenities and excellent location. A perfect opportunity for your next home or investment."
        )
    
    def generate_descriptions(self, image_files):
        """Generate descriptions for all images"""
        descriptions = {}
        
        print("✨ Generating property descriptions...")
        
        for image_path in image_files:
            description = self.generate_description(image_path)
            descriptions[image_path] = description
            
            filename = Path(image_path).name
            print(f"  ✓ Generated description for: {filename}")
            print(f"    {description[:80]}...")
        
        print(f"\n✅ Successfully generated {len(descriptions)} descriptions\n")
        return descriptions

if __name__ == "__main__":
    generator = DescriptionGenerator()
    # Test with processed images
    processed_images = list(Path("images/processed").glob("*.jpg"))
    generator.generate_descriptions([str(img) for img in processed_images])
