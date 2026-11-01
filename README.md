# video-knowledge

This is Wasim's knowledge base from YouTube videos that Claude has "learned". Claude reads it in later chats so its answers draw on these lessons, and nothing is stored on Wasim's computer.

## How it's organized
- `INDEX.md` maps topics to playbooks and lists every video learned. Start here.
- `playbooks/` holds short, distilled guidance per topic. This is what Claude reads to answer questions.
- `notes/` holds the full teach-back for each video: walkthrough with timestamps, numbers, action items, caveats and a quiz.
- `tools/extract-transcript.js` is the one-call browser script that pulls a video's transcript.
- `evals/` holds blind-grader results that check whether the notes captured the right points.

## How Claude uses it
- **Learning a video** (the `learn-youtube-video` skill): pull the transcript in the browser, write the notes, merge the lessons into the matching playbook, update the index, and commit here.
- **Answering later** (the `video-knowledge` skill): when a question matches a topic in the index, read that playbook first, and the notes only if more detail is needed.

The notes are Claude's own summaries. Raw transcripts are not stored here.
