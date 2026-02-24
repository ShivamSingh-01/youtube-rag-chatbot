from youtube_transcript_api import YouTubeTranscriptApi
from urllib.parse import urlparse, parse_qs
import re


def extract_video_id(url):
    if not url:
        return None
    
    parsed_url = urlparse(url)

    if parsed_url.hostname in ['www.youtube.com','youtube.com','m.youtube.com']:
        if parsed_url.path == '/watch':
            query = parse_qs(parsed_url.query)
            return query.get('v',[None])[0]

        elif parsed_url.path.startswith('/embed/'):
            return parsed_url.path.split('/')[2]

        elif parsed_url.path.startswith('/v/'):
            return parsed_url.path.split('/')[2]

    elif parsed_url.hostname in ['youtu.be']:
        return parsed_url.path[1:]

    match = re.match(r'(?:v=|\/)([0-9A-Za-z_-]{11}).*', url)

    if match:
        return match.group(1)

    return None



def get_transcript(video_url):

    video_id = extract_video_id(video_url)

    if not video_id:
        raise ValueError("Invalid YouTube URL")


    try:

        api = YouTubeTranscriptApi()

        transcript = api.fetch(video_id)

        full_text = " ".join([item.text for item in transcript])

        return full_text

    except Exception as e:
        raise Exception(f"Failed to get transcript: {str(e)}")