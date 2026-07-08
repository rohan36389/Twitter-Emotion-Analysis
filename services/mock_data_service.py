import random
import uuid
from datetime import datetime, timedelta

class MockDataService:
    def __init__(self):
        # Base realistic templates based on the user prompt
        self.themes = {
            "chatgpt": [
                "ChatGPT just wrote a Python script for me in 10 seconds. We are living in the future.",
                "AI is getting scary good. Just had a 30 min conversation with ChatGPT and forgot it wasn't human.",
                "Not sure how I feel about AI taking over writing jobs. ChatGPT is too efficient.",
                "I use ChatGPT every day for coding now. It's an incredible productivity boost!",
                "Anyone else notice ChatGPT being a bit lazy lately? It refused to write the full function."
            ],
            "tesla": [
                "Just took delivery of my Model Y. The acceleration is mind-blowing! 🚗⚡",
                "FSD beta just tried to turn into oncoming traffic... Tesla needs to fix this ASAP.",
                "Supercharger network is the only reason to buy a Tesla right now. Flawless experience.",
                "Build quality on my new Model 3 is unacceptable. Panel gaps everywhere.",
                "Love the minimalist interior of my Tesla, but I miss physical buttons sometimes."
            ],
            "iphone": [
                "The new iPhone 15 Pro is insanely light. Titanium was a great choice! 📱",
                "Battery life on the new iPhone is worse than my 13. Very disappointed.",
                "Upgraded to the new iPhone. USB-C is finally here, and I can throw away my lightning cables!",
                "Honestly, the new iPhone feels exactly like the last 3 generations. Skipping this one.",
                "The camera quality on the new iPhone is unbelievable. Night mode is crazy good."
            ],
            "virat kohli": [
                "King Kohli does it again! What a masterclass run chase. 👑🏏",
                "Virat Kohli's cover drive is the most beautiful shot in cricket.",
                "Form is temporary, class is permanent. So glad to see Kohli back in form!",
                "Why did Kohli play such a rash shot? We needed him to stay till the end.",
                "Unpopular opinion: Kohli's aggression is exactly what the Indian team needs."
            ],
            "marvel": [
                "Deadpool & Wolverine was everything I wanted and more! Marvel is back! 🍿",
                "The CGI in the latest Marvel movie looked so rushed. What happened to the quality?",
                "Nothing will ever top Endgame. The current MCU phases feel so disconnected.",
                "I don't care what anyone says, I'm still enjoying the new Marvel shows on Disney+.",
                "Marvel really needs to focus on quality over quantity right now."
            ],
            "nasa": [
                "NASA's Artemis mission is going to take us back to the moon! So exciting 🚀🌕",
                "Just saw the new James Webb Space Telescope images. Absolutely breathtaking.",
                "Why are we funding NASA when we have so many problems on Earth?",
                "The engineering behind NASA's rovers is mind-boggling. Human ingenuity at its finest.",
                "Can't wait to see humans on Mars in our lifetime. Go NASA!"
            ],
            "olympics": [
                "The opening ceremony at the Olympics was spectacular! 🏅",
                "So proud of our athletes bringing home the gold! Pure dedication.",
                "The refereeing in this Olympic event has been highly questionable.",
                "Watching the gymnastics finals. The level of skill is just inhuman.",
                "I love how the Olympics brings the whole world together for a few weeks."
            ],
            "empire state building": [
                "The Empire State Building at sunset was absolutely breathtaking. 🌆",
                "Waited 2 hours in line just to get to the top of the Empire State Building. Not worth it.",
                "Nothing beats the classic NYC skyline with the Empire State Building glowing at night.",
                "Ticket prices for the Empire State Building observatory are a complete ripoff now.",
                "Just proposed at the top of the Empire State Building! She said yes! 💍"
            ]
        }
        
        self.generic_templates = [
            "Just thinking about {keyword} today. It's pretty interesting.",
            "I can't believe how much {keyword} has changed over the years.",
            "Does anyone else have strong feelings about {keyword}?",
            "Just read a fascinating article about {keyword}.",
            "I have mixed feelings regarding {keyword}. Some good, some bad."
        ]
        
        self.usernames = ["TechGuru99", "NYC_Explorer", "SportsFanatic", "MovieBuff23", "CryptoKing", "NatureLover", "AI_Enthusiast", "DailyThoughts", "JustAUser", "OpinionatedBob"]
        self.display_names = ["Tech Guru", "NYC Explorer", "Sports Fanatic", "Movie Buff", "Crypto King", "Nature Lover", "AI Enthusiast", "Daily Thoughts", "Just A User", "Opinionated Bob"]

    def search(self, keyword: str, count: int = 20) -> list:
        """
        Simulates fetching posts for a given keyword.
        Matches the interface that RedditService (PRAW) will expose.
        """
        posts = []
        lower_keyword = keyword.lower()
        
        # Check if we have specific templates for this keyword
        matched_theme = None
        for theme_key in self.themes.keys():
            if theme_key in lower_keyword or lower_keyword in theme_key:
                matched_theme = theme_key
                break
                
        for _ in range(count):
            # Generate Text
            if matched_theme:
                # 80% chance to use theme specific, 20% generic
                if random.random() < 0.8:
                    text = random.choice(self.themes[matched_theme])
                else:
                    text = random.choice(self.generic_templates).format(keyword=keyword)
            else:
                text = random.choice(self.generic_templates).format(keyword=keyword)
            
            # Generate Mock Data matching Reddit structure
            user_idx = random.randint(0, len(self.usernames)-1)
            time_ago = datetime.now() - timedelta(minutes=random.randint(1, 1440))
            
            post = {
                "id": f"t3_{uuid.uuid4().hex[:6]}",
                "username": self.usernames[user_idx],
                "display_name": self.display_names[user_idx],
                "text": text,
                "hashtags": [f"#{keyword.replace(' ', '')}"],
                "timestamp": time_ago.strftime("%Y-%m-%dT%H:%M:%SZ"),
                "likes": random.randint(0, 5000),
                "comments": random.randint(0, 500),
                "shares": random.randint(0, 100),
                "profile_image": "https://via.placeholder.com/50",
                "post_image": None,
                "language": "en",
                "location": "Global"
            }
            posts.append(post)
            
        return posts
        
    def get_posts(self, keyword: str, count: int = 20) -> list:
        return self.search(keyword, count)

    def get_trending_posts(self, keyword: str, count: int = 20) -> list:
        return self.search(keyword, count)
