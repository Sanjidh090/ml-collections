# CQ Exam Prep

**Pick complete questions from past papers. Learn the reasoning in Bangla. Write the answer in English.**

A study workflow for exams where you choose a fixed number of multi-part questions from each section. Bring a question bank and the lecture notes you actually use. The tutor checks the exam rules, looks for overlapping topics and teaches the first subpart.

## Start a new chat

Attach your past papers and lecture notes. If the skill is installed, paste this prompt.

> @cq-exam-prep I have 90 minutes for Section B. Choose three complete CQs and one backup from the latest paper. Check the older papers for overlap. Teach me in Bangla, keep the technical terms in English, and show the original diagrams. Start with one small question and wait for my answer.

For a textbook session, try this instead.

> @cq-exam-prep Teach sections 5.3, 5.4, 5.6 and 5.7 from the attached book. Verify the headings. Show how each derivation leads to the next, then solve a past-paper numerical. Exam mode, no questions.

## Use the files

- **Already installed** — Mention `@cq-exam-prep` in a new chat and attach the materials for that session.
- **Using a different assistant** — Open [SKILL.md](./SKILL.md), copy its instructions into the chat and add your study request. This works without automatic skill discovery.
- **Using a skill-aware client** — Copy the entire `cq-exam-prep` folder into the skill directory your client supports. [agents/openai.yaml](./agents/openai.yaml) provides the display name and starter prompt.

No scripts, API keys or course files are required to read the instructions. A fresh chat needs access to the papers to verify question numbers, figures and marks.

## Choose your pace

| Say | What happens |
| --- | --- |
| “Let’s survive. Three CQs.” | Check section rules, map every subpart, choose a backup and start the highest-value topic. |
| “Chat mode, I’m eating.” | One short explanation and one prediction at a time. |
| “Exam tomorrow. No questions.” | Full derivations, English answers, worked maths, common mistakes and a revision sheet. |
| “Let me solve. Don’t tell me yet.” | One problem with hints on demand. The answer stays hidden. |
| “Forgot” | Get a memory cue and return to the same step. |
| “Ans and next” | See the solution and move forward. |
| “Handoff” | Get a short progress note to paste into another chat. |

## A sample exchange

*Original practice example*

**Tutor** — একটা 50 MVA load-এর power factor 0.8। Real power কত?

**Student** — 40 MW

**Tutor** — ঠিক। $P=S\cos\phi$, তাই 50 × 0.8 = 40 MW। এবার প্রশ্নে 50 **MW** দেওয়া আছে। একই power factor হলে apparent power কত MVA?

The second problem checks whether the learner can reverse the calculation. A worked example counts as **explained**. An independent solution counts as **solved independently**.

## Continue in another chat

Ask for a handoff before switching chats. Copy the result alongside the relevant files. Here is an example you can adapt.

> Course — Power System Analysis I

> Reference — 2024 regular paper, Section B

> Goal — Three complete CQs and one backup

> Pace — Chat mode, Bangla explanations, English exam answers

> Progress — Section A reviewed. Section B untouched.

> Next — Check the Section B choices, map the marks and start the first selected subpart.

The tutor distinguishes verified past questions from original practice. Past repetition helps prioritize revision. It cannot guarantee the next paper or a score.
