# Snowflake Cortex AI SQL playbook

These are distilled lessons from a Snowflake bootcamp video (Nov 2025). Claude reads this file for questions about Snowflake, Cortex AI SQL, running LLMs inside SQL, or analyzing unstructured data (call audio, PDFs, chats, support tickets), including analyst interview questions.

- Use it for concepts and patterns.
- Names, availability and models may have changed since then. Check docs.snowflake.com before giving exact syntax.

## What it is
Cortex AI SQL functions run LLM work inside ordinary SQL, right where the data lives. That turns unstructured data into columns you can query.

- **AI_TRANSCRIBE:** audio to text, multilingual, with speaker-level timestamps
- **AI_TRANSLATE:** translate text (e.g. to English)
- **AI_SENTIMENT:** returns positive / neutral / negative / mixed
- **AI_CLASSIFY:** multimodal (text and images); improves when labels have descriptions and there's a task description (plain labels are OK for simple cases)
- **AI_EXTRACT:** pulls named fields or answers from text, PDFs or images
- **AI_PARSE_DOCUMENT:** LAYOUT mode with page split outputs markdown that keeps tables and headings
- **AI_COMPLETE:** a general LLM call, e.g. with LISTAGG + GROUP BY to summarize by group, or as an LLM judge returning JSON
- **AI_FILTER:** a natural-language condition, e.g. inside joins
- **On top:** Cortex Analyst (text-to-SQL) and Snowflake Intelligence for business users

## Patterns worth reusing
- **Call-center pipeline:** transcribe (speaker) → flatten to one string → translate → sentiment → classify → 50-word summary → one table.
- **Audit self-reported fields:** have AI classify and score sentiment on chats, normalize the scales so they match the reps' self-reports, then flag mismatches as coaching or celebration opportunities.
- **LLM-as-judge:** use AI_COMPLETE (Claude Sonnet 4.5 in the lab) to check ticket-vs-chat alignment. It returns JSON (aligned / partial / misaligned, confidence, explanation, severity); parse it into flag columns.
- **Keep document structure:** parse documents in LAYOUT mode, because a table's shape is data.

## Lab setup gotchas
- Free trial: Enterprise edition, AWS, US West.
- Enable cross-region models with `CORTEX_ENABLED_CROSS_REGION = 'ANY_REGION'`.
- Click "Run all" early, since transcription is slow.
- Re-running without dropping tables duplicates rows: 101 files → 202 rows on a clean run, but 404 after a rerun.

## Sources
- [notes/snowflake-cortex-ai-sql-bootcamp.md](../notes/snowflake-cortex-ai-sql-bootcamp.md): https://www.youtube.com/watch?v=ztLylokOBjs
