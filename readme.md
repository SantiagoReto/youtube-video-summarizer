# YouTube Video Summarizer (Python)

A small Python CLI that takes a YouTube link, fetches the video transcript (when available), and generates a structured English summary using OpenAI gpt-4o-mini model.

## What it does
1. Prompts you for a YouTube URL
2. Extracts the video ID (supports `youtube.com/watch?v=...`, `m.youtube.com/watch?v=...`, `youtu.be/...`, and `youtu.be/watch?v=...`)
3. Fetches the transcript via `youtube-transcript-api`
4. Sends the transcript text to OpenAI and prints:
   - TL;DR
   - Key points (5 bullets)
   - Action items (if any)
   - Quotes (optional)


## Limitations
- **Transcript availability:** If the video has no transcripts (or transcripts are disabled), the app will not be able to get the transcripts.
- **URL formats:** Does **not** support `youtube.com/shorts/<id>`, `youtube.com/embed/<id>`, or pasting the raw 11‑char ID (unless you add support).
- **Language handling:** Prefers generated English; otherwise it uses whatever transcript exists. The output is always in English.
- **Long videos:** The full transcript is sent in one request. Very long videos may hit token limits, cost more, or error.