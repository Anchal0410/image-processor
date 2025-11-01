"""
Social Media Prep Module
Prepares content for social media posting (simulated)
"""

import json
from pathlib import Path
from datetime import datetime

class SocialMediaPrep:
    def __init__(self, output_dir="output"):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        
        # Common real estate hashtags
        self.hashtags = [
            "#realestate", "#property", "#dreamhome", "#househunting",
            "#luxuryhomes", "#realestateagent", "#homesforsale", "#newhome"
        ]
    
    def create_post(self, image_path, description, post_number):
        """Create a single social media post"""
        # Generate hashtags (rotate to add variety)
        selected_hashtags = self.hashtags[:5]
        hashtags_text = " ".join(selected_hashtags)
        
        post = {
            "post_id": post_number,
            "image_path": image_path,
            "image_filename": Path(image_path).name,
            "caption": f"{description}\n\n{hashtags_text}",
            "description": description,
            "hashtags": selected_hashtags,
            "platform": "Instagram/Facebook",
            "status": "ready_to_post",
            "created_at": datetime.now().isoformat()
        }
        
        return post
    
    def prepare_all_posts(self, descriptions_dict):
        """Prepare all social media posts"""
        posts = []
        
        print("📱 Preparing social media posts...")
        
        for idx, (image_path, description) in enumerate(descriptions_dict.items(), 1):
            post = self.create_post(image_path, description, idx)
            posts.append(post)
            print(f"  ✓ Post {idx} prepared: {Path(image_path).name}")
        
        # Save to JSON file
        output_file = self.output_dir / "social_posts.json"
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(posts, f, indent=2, ensure_ascii=False)
        
        print(f"\n✅ All posts saved to: {output_file}\n")
        return posts
    
    def display_preview(self, posts):
        """Display a preview of all posts"""
        print("="*60)
        print("📋 SOCIAL MEDIA POSTS PREVIEW")
        print("="*60)
        
        for post in posts:
            print(f"\n📸 POST #{post['post_id']}")
            print(f"Image: {post['image_filename']}")
            print(f"Platform: {post['platform']}")
            print(f"\nCaption:")
            print(f"{post['caption']}")
            print("-"*60)
        
        print(f"\n✨ Total posts ready: {len(posts)}")
        print("="*60)

if __name__ == "__main__":
    # Test
    prep = SocialMediaPrep()
    test_descriptions = {
        "images/processed/property_1.jpg": "Modern 3-bedroom house with stunning architecture.",
        "images/processed/property_2.jpg": "Luxurious condo with amazing views."
    }
    posts = prep.prepare_all_posts(test_descriptions)
    prep.display_preview(posts)
