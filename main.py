import re
from youtube_transcript_api import YouTubeTranscriptApi, NoTranscriptFound
from openai import OpenAI
from config import OPENAI_API_KEY, SYSTEM_PROMPT, CHAT_MODEL

youtube_id_re = re.compile(r"^(?:https?:\/\/)?(?:www\.)?(?:youtu\.be\/(?:watch\?(?:[^#&]*&)*v=)?|(?:m\.)?youtube\.com\/watch\?(?:[^#&]*&)*v=)([A-Za-z0-9_-]{11})")


# Extract the video id with Regex
def extract_youtube_video_id(link):
    video_id = youtube_id_re.search(link)
    if not video_id:
        return None
    return video_id.group(1)


# Get the video transcript using youtube_transcript_api
def get_transcript_text(video_id):
    ytt = YouTubeTranscriptApi()

    transcript_list = ytt.list(video_id)

    try:
        transcript = transcript_list.find_generated_transcript(['en']).fetch()
    except NoTranscriptFound:
        candidate = next((t for t in transcript_list if t.is_generated), None)
        if candidate is None:
            candidate = next(iter(transcript_list), None)
        if candidate is None:
            raise RuntimeError("Este vídeo não tem transcripts disponíveis.")
        transcript = candidate.fetch()

    transcript_text = " ".join(snippet.text for snippet in transcript).strip()
    return transcript_text

# Generate summary and action items based on transcript using OpenAI
def summarize(transcript_text):
    print("Generating summary and action items...")

    client = OpenAI(api_key=OPENAI_API_KEY)

    response = client.responses.create(
        model=CHAT_MODEL,
        input=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": f"Summarize the transcript below:\n\n---\n{transcript_text}\n---"}
        ]
    )

    summary = response.output_text

    return summary

# Ask the user the youtube video link he wants to summarize until we find a valid video id
def main():
    youtube_video_link = input("Insert the youtube video link that you would like to summarize: ").strip()
    
    while True:
        video_id = extract_youtube_video_id(youtube_video_link)
        if video_id is None:
            youtube_video_link = input(f"Sorry, couldn't find any valid video ID in {youtube_video_link}.\nEnter a new link: ")
        else:
            break
    print(f"Video Id found: {video_id}")
    transcript_text = get_transcript_text(video_id)
    summary = summarize(transcript_text)
    print(summary)


if __name__ == "__main__":
    main()