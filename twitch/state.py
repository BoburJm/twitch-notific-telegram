from typing import Optional
from datetime import datetime

class StreamState:
    """Manages stream state to prevent duplicate notifications"""
    
    def __init__(self):
        self.is_live = False
        self.last_stream_id = None
        self.last_notification_time = None
        self.current_stream_data = None
    
    def should_notify(self, is_live: bool, stream_data: Optional[dict] = None) -> bool:
        """
        Determine if we should send a notification
        Returns True if streamer just went live (wasn't live before)
        """
        if not is_live:
            # Stream ended
            if self.is_live:
                self.is_live = False
                self.current_stream_data = None
                print(f"Stream ended at {datetime.now()}")
            return False
        
        # Stream is live
        if not self.is_live:
            # Just went live
            self.is_live = True
            self.current_stream_data = stream_data
            self.last_notification_time = datetime.now()
            print(f"Stream started at {datetime.now()}")
            return True
        
        # Already live, no notification needed
        return False
    
    def get_current_status(self) -> dict:
        """Get current stream status for debugging"""
        return {
            'is_live': self.is_live,
            'last_notification': self.last_notification_time,
            'current_stream': self.current_stream_data
        }

# Global state instance
stream_state = StreamState()
