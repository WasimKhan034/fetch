# Snowflake Cortex AI SQL: Extracting Insights From Multimodal Customer Service Data (AI Bootcamp)

- **Channel:** Snowflake Developers · **Length:** 55:05 · **Published:** Nov 19, 2025 (from the page, not the transcript)
- **URL:** https://www.youtube.com/watch?v=ztLylokOBjs
- **Host:** James (surname unclear in the captions) · **Learned:** Nov 1, 2026 · **Source:** YouTube auto-captions

## The point
Snowflake's Cortex AI SQL functions let you run LLM work inside ordinary SQL queries, right where your data already lives: transcribing, translating, scoring sentiment, classifying, extracting, parsing documents and summarizing. That turns messy data such as call audio, PDFs and chat logs into tables you can analyze. The hands-on lab builds this for a customer service center.

## Walkthrough
- **0:00 Setup:** Sign up for a free trial. Pick the **Enterprise** edition on **AWS, US West** to get the full feature set the lab needs.
- **2:10 Why it matters:** "No AI strategy without data strategy." Clean, well-structured input matters even for LLMs. He claims 80% of enterprise data is unstructured and growing about 60%.
- **4:20 and 7:30–9:40 Platform pitch:** Snowflake pitches itself as one governed place for your data and AI. It offers model choice (Anthropic, OpenAI, Snowflake's own, open source), plus security, guardrails and observability. Interfaces are the SQL API, REST API, Snowsight, Streamlit and notebooks. Cortex Analyst does text-to-SQL, and Snowflake Intelligence serves business users.
- **6:30 Function tour:** classify/split, extract (including layout → markdown), transcribe, sentiment, translate, embeddings, summarize, and analysis.
- **10:30 Function examples:**
  - **AI_CLASSIFY** is multimodal: it works on images and text (e.g. warehouse photos, damaged vs. not).
  - **AI_EXTRACT** answers questions from PDFs or images. Examples: the CEO and company named in a filing; daily specials, coffee price and cheapest dessert from a photo of a chalkboard menu.
  - **AI_TRANSCRIBE** turns audio into text and handles multiple languages.
  - **AI_COMPLETE** works inside a SELECT, e.g. with LISTAGG and GROUP BY to summarize issues by product.
  - **AI_FILTER** acts as a natural-language condition in joins (e.g. matching news to a trading screener). He says this improves cost, performance and accuracy.
- **15:50 Why Cortex:** It's easy (plain SQL), connected (works across structured and unstructured data), and trusted (built on RBAC governance).
- **16:50 Lab setup:**
  - Open the quickstart, then download `setup.sql` and the notebook.
  - Workspaces are replacing worksheets as the in-Snowflake IDE.
  - Create the database and schema, and enable cross-region Cortex: `CORTEX_ENABLED_CROSS_REGION = 'ANY_REGION'`.
  - Create an S3 stage holding the call audio, plus tables for transcription results, chat logs, support tickets and company FAQs.
- **21:00 Notebook:** Import it, start it, and click **Run all** right away, because transcribing 101 audio files is slow.
- **23:00 Audio pipeline:** AI_TRANSCRIBE at **speaker** granularity (so you know who said what) → flatten into one string → AI_TRANSLATE to English → AI_SENTIMENT → AI_CLASSIFY → AI_COMPLETE ("summarize this call in 50 words") → one combined table, then drop the temp tables.
  - **Sentiment:** the first four calls came out negative and the fifth positive. One negative call was about a 30% home-insurance premium increase.
  - **Classify:** each label gets a description (fraud & security; technical/system errors; payments & transactions), plus an overall task description. The premium call landed in payments.
  - **Row count:** you should see 202 rows. His run showed 404 because he had re-run it.
  - In a separate session (not this lab), he used these features to build a rep-coaching model.
- **33:40 PDFs:** AI_PARSE_DOCUMENT in **LAYOUT** mode with page splitting. It outputs markdown that keeps headings and complex nested tables, which flat OCR loses: "shape is data."
- **37:40 Chats vs. tickets:**
  - Flatten the chats, then run AI_CLASSIFY with a plain label list. He says plain labels are fine for simple cases, but descriptions perform better.
  - AI_SENTIMENT returns positive, neutral, negative or mixed, while reps self-report positive, neutral, negative or very negative. **Normalize** the two scales, then flag mismatches in category or sentiment as coaching or celebration opportunities.
  - AI_EXTRACT pulls the issue, product, error message, whether a resolution was given, satisfaction and urgency.
- **45:00 LLM-as-judge:** AI_COMPLETE with **Claude Sonnet 4.5** checks whether each ticket matches its chat. It returns JSON (aligned / partial / misaligned, plus confidence, explanation and severity), which is then parsed into flags. Example: a ticket about billing-dashboard CSV exports was linked to a chat about automated backups.
- **49:15 Recap:** Not shown in the video: image checks such as a photo of a server on fire. To earn the badge, take the quiz (two attempts) by Nov 30, 2025. More at quickstarts.snowflake.com and docs.snowflake.com.

## Functions and numbers
- **Functions:** AI_TRANSCRIBE, AI_TRANSLATE, AI_SENTIMENT, AI_CLASSIFY, AI_EXTRACT, AI_PARSE_DOCUMENT (LAYOUT mode), AI_COMPLETE, AI_FILTER. Also Cortex Analyst, Snowflake Intelligence, and embeddings.
- **Trial settings:** Enterprise edition, AWS, US West. Cross-region set to ANY_REGION.
- **Data:** 101 audio files, giving 202 rows on a clean run.
- **Prompts:** summaries in 50 words; ticket/chat alignment judged by Claude Sonnet 4.5 and returned as JSON.
- **Tips:** label descriptions improve classification (plain labels are OK for simple cases); normalize sentiment scales before comparing; LAYOUT mode keeps table structure.

## Do this next
1. Start a trial (Enterprise, AWS US West) and run the quickstart end to end.
2. On one of your own tables, try `AI_COMPLETE` with `LISTAGG ... GROUP BY`.
3. When accuracy matters, give each label a description and include a task description.
4. Use an LLM-as-judge step that returns JSON to audit self-reported fields.

## Pinch of salt
- The video is a year old (Nov 2025). Function names, availability and models may have changed, and the badge deadline (Nov 30, 2025) has passed.
- The 80% and 60% figures are unsourced vendor claims, and the first ~17 minutes are mostly product pitch (the lab starts at 16:51).
- At 24:12 he says "AI transcribe" where he means translate, so don't copy that mix-up.
- The on-screen SQL isn't in the transcript, so use the quickstart's code rather than these notes for exact syntax.

## Check yourself
1. What order does the audio pipeline run in?
2. Why use LAYOUT mode when parsing PDFs?
3. Why normalize sentiment before comparing it to the reps' self-reports?
4. What makes AI_CLASSIFY more accurate?
5. In the ticket-vs-chat step, what does the model judge, and in what format does it answer?
