from urllib.parse import parse_qs, urlparse

def get_video_id(url: str) -> str | None:
    """
    Extracts the video ID from a supported YouTube URL.

    Args:
        url: A string containing the video URL.
    
    Returns:
        A string containing the video identifier, if it could be extracted; otherwise, `None`.
    """
    parsed_url = urlparse(url)
    params = parse_qs(parsed_url.query)

    if 'v' in params:
        return params['v'][0]
    
    if parsed_url.hostname == 'youtu.be':
        return parsed_url.path.lstrip('/')
    
    if parsed_url.hostname == '/shorts/':
        return parsed_url.path.split('/shorts/')[1].lstrip('/')[0]
    
    return None