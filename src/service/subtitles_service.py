from typing import List

from youtube_transcript_api import YouTubeTranscriptApi
from youtube_transcript_api._errors import (
    TranscriptsDisabled,
    NoTranscriptFound,
    VideoUnavailable
)

from ..utils import get_video_id

class SubtitleError(Exception):
    """Base exception for the subtitle retrieval service, intended for the UI layer"""

class GetSubtitles:
    """
    A service for downloading and cleaning up text-based subtitles from YouTube videos

    Designed for use in the backend layer of a Streamlit dashboard: retrieves
    Extracts the video ID from the link, requests subtitles in priority languages, and merges them
    them into a single, cleaned-up string.
    """

    def get_subtitles(self, url: str, lang: List[str]) -> str:
        """
        Retrieves and cleans subtitles from a YouTube video link

        Args:
            url: A string containing the video URL
            lang: List of language codes

        Returns:
            Merged subtitle text

        Raises:
            SubtitleError: Error retrieving subtitles
        """
        transcript = YouTubeTranscriptApi()
        video_id = get_video_id(url)
        
        try:
            raw_text = transcript.fetch(video_id=video_id, languages=lang)
        except TranscriptsDisabled:
            raise SubtitleError('Subtitles are disabled for this video')
        except NoTranscriptFound:
            raise SubtitleError(f'Subtitles in the requested languages {lang} ​​were not found')
        except VideoUnavailable:
            raise SubtitleError('Video not available')
        except Exception as e:
            raise SubtitleError(f'Unexpected error while retrieving subtitles: {e}')

        parts_text: List = []

        for item in raw_text:
            chunk = item['text'] if isinstance(raw_text, dict) else getattr(item, 'text', '')

            cleaned = chunk.replace('\n', '').strip()

            if cleaned:
                parts_text.append(cleaned)

        return ' '.join(parts_text)


        