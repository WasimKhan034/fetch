# AI consulting and FDE playbook

These are distilled lessons from videos Wasim had Claude learn. Claude reads this file when answering questions about AI consulting, AI automation agencies, forward-deployed engineering (FDE), client discovery, scoping, or deploying and evaluating AI systems for a business.

- When you use a framework, say where it came from (e.g. "Nick Saraev's RACE method").
- Treat creators' revenue claims as unverified.

## Core method
From Nick Saraev, "How I'd Make $12,373/Mo as an AI Consultant in 2027" (Oct 2026). There are six steps, and only one is building (about 15% of the work).

1. **Find the bottleneck.** This is the Theory of Constraints from Goldratt's *The Goal* (1984): a system runs only as fast as its slowest step, so speeding up anything else changes nothing.
   - **RACE:** Reach (eyeballs) → Acquire (booked calls, opt-ins) → Convert (closes) → Expand (lifetime value). Prefer these growth stages over fulfillment, which is rarely the constraint.
   - **Discovery call:** walk RACE and ask for a number at each stage. The worst relative conversion is the bottleneck.
   - **Example:** 1,000 views/day → 10 meetings (1%) → 1 close, against a ~25–30% norm, means sales is the bottleneck.
2. **Goal factoring** (from CFAR / LessWrong). Keep asking "how would we achieve this?" until you reach concrete actions. Spend about 15 minutes, then hand the tree to Claude for an action plan.
3. **Build** with Claude and connectors.
   - Pull the data (e.g. Meta ads from the last 90 days) and rank it by a business metric (cost per lead).
   - Generate variants and create them in a safe state (paused).
   - A human QAs before anything goes live.
4. **Deploy** so the client owns it and you are not the bottleneck.
   - Scripts with no AI go on serverless hosts (Modal, Trigger).
   - Flows with AI become skills plus scheduled routines in the client's own Claude Team or Enterprise account.
   - He says you *can* build 20–30 of these per client.
5. **Evals.** Outputs are a distribution, so run a system about 10 times, score each run out of 10, and average. Re-run after changes and after new models ("hill climbing").
6. **Team sync.** Hold a weekly call where the best performer demos what they did.
   - Have AI mine their chat logs for the implicit SOP, update a shared skill, and push it to everyone.
   - Use pods of about 5–12 once there are 50+ staff.

Then repeat: fixing one constraint exposes the next.

**Before taking a project, check three things:**
- It is a growth (RACE) bottleneck with ROI.
- You are improving a process that already works, not inventing a new one.
- The metric is tracked. If it isn't, agree on measurement up front, or your results will look invisible.

**Positioning:**
- Your outside view is a large part of the value.
- Hand over the IP and infrastructure.
- Outcome guarantees are possible; his example is "$50K in 60 days or you don't pay."

## Applying it to FDE questions (Claude's synthesis, not from the video)
The FDE loop maps closely onto the six steps:
- discovery → the bottleneck plus its numbers
- scoping → goal factoring
- delivery → build and deploy inside the customer's environment
- success → evals plus adoption (team sync)

For interview stories, use this shape: the constraint found (with its metric) → the actions taken → the system shipped → the measured lift → how it was handed off.

## Caveats
- Saraev's figures are self-reported: about $70K/mo at his agency, and a client who went from $3M to about $10M/mo (he says 3.5×; it's about 3.3×).
- Parts of the video sell his Maker School.

## Sources
- [notes/ai-consultant-2027-nick-saraev.md](../notes/ai-consultant-2027-nick-saraev.md): https://www.youtube.com/watch?v=25KVZUg56_s
