# How I'd Make $12,373/Mo as an AI Consultant in 2027 (Course)

- **Channel:** Nick Saraev · **Length:** 28:24 · **Published:** ~Oct 30, 2026 (the page also showed the title "A Practical Guide to Becoming an AI Consultant in 2027"; title, date and channel come from the page, not the transcript)
- **URL:** https://www.youtube.com/watch?v=25KVZUg56_s
- **Learned:** Nov 1, 2026 · **Source:** YouTube auto-captions

## The point
AI consulting means finding work inside a business that AI could do, putting a system in place, and getting paid for the result. Nick's method has six steps, and only one of them is building. The other ~85% is diagnosing the right problem and making the fix stick.

## Walkthrough
- **0:00 Why this job:** As AI automates jobs, the person who does the automating keeps their value. His agency, LeftClick, hit around $70K/month. Most owners know AI matters but have no solution yet. He cites a Census figure: roughly 15–20% of US businesses used AI between Dec 2025 and May 2026.
- **2:00 The six steps:** (1) find the bottleneck, (2) goal-factor it, (3) build, (4) deploy, (5) iterate with evals, (6) sync the team. Then repeat.
- **3:00 Step 1, find the bottleneck:** This is the Theory of Constraints from Eliyahu Goldratt's *The Goal* (1984). A system moves only as fast as its slowest step, and speeding up anything else changes nothing. Example: a business swimming in leads that takes 2–3 days to reply needs faster replies, not better ads.
- **5:00 RACE:** He uses RACE to locate the bottleneck. **R**each = eyeballs. **A**cquire = turning attention into interest (booked calls, opt-ins). **C**onvert = closing deals for money. **E**xpand = raising lifetime value (LTV). Focus on these front-end growth stages. Fulfillment is rarely the constraint because most businesses lack the volume for it to be.
- **7:00 Discovery call:** Walk RACE one letter at a time and ask for numbers. The stage with the worst relative conversion is usually the bottleneck. Pick something that actually hurts, not a buzzword offer like "AI governance compliance."
- **7:40 Worked example:** A ~$50K/mo agency gets 1,000 views a day and books 10 meetings (1%, fine), but closes only 1 of 10. Industry norm is about 25–30%, so the bottleneck is sales. From then on he talks only about sales: training, AI follow-up, SOPs, and a teleprompter-style script overlay. A similar fix took one client from ~$3M to ~$10M a month.
- **10:00 Step 2, goal factoring:** This comes from CFAR and the LessWrong community. Start from the goal and keep asking "how would I achieve that?" until you reach concrete actions. Example: more reach → more ad eyeballs → raise the budget ($5K → $10K), add a platform, or add more creatives → find winning ads, rewrite hooks and headlines, remake them in new formats. It takes about 15 minutes, then you hand the tree to Claude for an action plan. With a good frontier model he guesses "probably more than an 80% hit rate."
- **12:00 Step 3, build:** Connect Claude to the client's Meta ad account with a connector.
  - His prompt has Claude pull every active ad from the last 90 days, group them, and rank by cost per lead.
  - For each top ad, Claude writes 5 hooks, 5 headlines, 5 primary texts and offer variants, then creates them as **paused** ads and summarizes what changed.
  - Claude also pulls ideas from the Facebook Ad Library. A human QAs everything before anything goes live.
  - The idea: spin 1–2 good ads into ~500 variants, test them, and kill the losers.
  - Much of the consultant's value is being an outsider who sees what the owner can't. He offers guarantees like $50K in 60 days or no pay.
- **16:00 Step 4, deploy:** Hand the client a system that runs without you. That gives them IP and keeps you from becoming the bottleneck.
  - With no AI in the flow, host the scripts on a "neocloud" like Modal or Trigger.
  - With AI in the flow, use Claude Code routines or scheduled tasks: run the task once, turn it into a skill (a written SOP), connect the tools, and schedule it in the cloud.
  - He says you *can* build 20–30 of these per client, which is attributable recurring value.
  - Set everything up inside the client's Claude Team or Enterprise account. One onboarding call covers access and 2FA.
- **19:00 Step 5, evals:** AI gives a *distribution* of outputs, so one good run proves little. Run each system about 10 times, score each run out of 10, and use the average as your baseline. Re-run after every change, and for enterprises after every new model or harness. That's "hill climbing," and the token cost is small next to the cost of not doing it.
- **21:00 Step 6, team sync:** Build a container that lets the team train itself rather than training people by hand.
  - Hold a weekly call. With 50+ staff, split into pods of about 5–12.
  - The week's best performer walks everyone through what they did.
  - AI audits that person's chat logs for the implicit SOP, turns it into a new or updated skill, and pushes it to everyone on the Team plan.
  - Weekly is the 80/20. He doesn't attend these calls himself.
- **24:00 Repeat:** Goldratt's last step is to not let inertia become the constraint. Fixing one bottleneck exposes the next, so keep reviewing.
- **25:00 Three must-haves:**
  1. Only work on RACE growth bottlenecks. Automating broken or no-ROI processes is "Sisyphus" work.
  2. Improve systems that already work (20% → 100% of potential). Don't invent new ones; inventing is developer or SaaS work, not consulting.
  3. Make sure the bottleneck is measured. Otherwise your results lag and the client asks what you've done. Demand measurement at the start.
- **27:00 Close:** Tools change, but this method won't. He closes with a pitch for Maker School: 90 days to your first customer or a refund, currently 50% off.

## Frameworks, steps and numbers
- **RACE:** Reach → Acquire → Convert → Expand
- **Six steps:** bottleneck → goal factoring → build → deploy → evals → team sync. Building is ~15%.
- **Example funnel:** 1,000 views/day → 10 meetings → 1 close (healthy close rate is ~25–30%)
- **Ad prompt:** last 90 days; rank by cost per lead; 5 hooks / 5 headlines / 5 texts; create as paused ads; human QA
- **Evals:** ~10 runs, each scored /10, averaged; re-run on changes and new models
- **Team sync:** weekly; pods of 5–12 when you have 50+ people
- **Deploy:** Modal or Trigger for non-AI scripts; Claude routines or scheduled tasks for AI flows; "you can build like 20 or 30" per client
- **Tools named:** Claude (Code, Team/Enterprise, connectors), Codex, Meta Ads connector, Facebook Ad Library
- **Reading:** *The Goal* by Eliyahu Goldratt (1984)

## Do this next
1. Read *The Goal*.
2. Write a RACE discovery script with one numbers question for each stage.
3. Goal-factor one real bottleneck for 15 minutes, then give the tree to Claude.
4. Build one system, turn it into a skill, run it 10× and score it.
5. Before you pitch, confirm the bottleneck is tracked.

## Pinch of salt
- The "$12,373/mo" in the title is never explained in the video.
- The revenue claims are his own and unverified: $70K/mo, $3M → $10M, "doubled their business." He calls the client result 3.5x, but $3M → $10M is about 3.3x.
- The Anthropic CFO remark and the Census stat are paraphrased loosely. The ">80% hit rate" and the 85/15 split are his rough guesses.
- This is partly a sales video: Maker School is pitched twice.
- The auto-captions write "cloud" for Claude and "Enthropic" for Anthropic. The on-screen diagrams (RACE, the goal tree) aren't in the transcript.

## Check yourself
1. What does RACE stand for, and which stage was the bottleneck in the agency example?
2. Why does speeding up a step that isn't the bottleneck do nothing?
3. Goal-factor "get more booked calls" two levels down.
4. Why run a skill about 10 times before trusting it?
5. What three things must be true before you take on a project?
