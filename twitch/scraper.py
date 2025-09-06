import httpx
import re
from typing import Optional, Dict
from utils.config import config

class TwitchScraper:
    """Scrape Twitch without API - no credentials needed"""
    
    def __init__(self):
        self.base_url = "https://www.twitch.tv"
    
    async def is_stream_live(self, streamer_login: str) -> tuple[bool, Optional[Dict]]:
        """
        Check if streamer is live by scraping their page
        Returns: (is_live: bool, stream_data: dict or None)
        """
        try:
            url = f"{self.base_url}/{streamer_login}"
            
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
            }
            
            async with httpx.AsyncClient() as client:
                response = await client.get(url, headers=headers, timeout=10)
                response.raise_for_status()
                html = response.text
            
            # Check if live by looking for specific text/elements
            is_live = 'isLiveBroadcast' in html or '"isLive":true' in html
            
            if not is_live:
                return False, None
            
            # Extract stream info from HTML
            stream_data = {
                'title': self._extract_title(html),
                'thumbnail_url': f"https://static-cdn.jtvnw.net/previews-ttv/live_user_{streamer_login}-1280x720.jpg",
                'stream_url': url,
                'viewer_count': self._extract_viewers(html),
                'started_at': None,  # Hard to extract from scraping
                'game_name': self._extract_game(html)
            }
            
            return True, stream_data
            
        except Exception as e:
            print(f"Error scraping stream status: {e}")
            return False, None
    
    def _extract_title(self, html: str) -> str:
        """Extract stream title from HTML"""
        try:
            # Look for title in meta tags
            title_match = re.search(r'<meta property="og:description" content="([^"]*)"', html)
            if title_match:
                return title_match.group(1)
            
            # Fallback patterns
            title_patterns = [
                r'"title":"([^"]*)"',
                r'<title>([^<]*)</title>'
            ]
            
            for pattern in title_patterns:
                match = re.search(pattern, html)
                if match:
                    title = match.group(1)
                    if 'Twitch' not in title:
                        return title
            
            return "Live Stream"
        except:
            return "Live Stream"
    
    def _extract_viewers(self, html: str) -> int:
        """Extract viewer count from HTML"""
        try:
            # Look for viewer count patterns
            viewer_patterns = [
                r'"viewersCount":(\d+)',
                r'(\d+) viewers',
                r'(\d+)\s*зрителей'  # Russian
            ]
            
            for pattern in viewer_patterns:
                match = re.search(pattern, html)
                if match:
                    return int(match.group(1))
            
            return 0
        except:
            return 0
    
    def _extract_game(self, html: str) -> str:
        """Extract game name from HTML"""
        try:
            # Look for game/category
            game_patterns = [
                r'"game":{"displayName":"([^"]*)"',
                r'"categoryName":"([^"]*)"',
                r'<meta property="og:title" content="[^"]*playing ([^"]*)"'
            ]
            
            for pattern in game_patterns:
                match = re.search(pattern, html)
                if match:
                    return match.group(1)
            
            return "Just Chatting"
        except:
            return "Just Chatting"

# Global scraper instance
twitch_scraper = TwitchScraper()
