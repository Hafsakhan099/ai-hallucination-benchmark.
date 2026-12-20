# AI-use log (draft, edit with your own details)

Team: [names, roll numbers]   Course: Probability & Statistics, Section A   Project 10

## Tools used
| Tool | Version / date | Used for |
|---|---|---|
| ChatGPT | [model, date, free/paid, web search on/off] | Subject of the experiment (answered the 200 questions) |
| Gemini | [model, date, free/paid, web search on/off] | Subject of the experiment |
| Claude | [model, date] | Helped design questions, write analyze.py, draft report, LinkedIn post |

## Key prompts (summary)
1. "Pick project 10, build the starter kit" -> questions.csv, analyze.py, README.
2. "Give me harder questions that cause errors" -> questions_v2.csv (kept 60 easy + 40 hard).
3. "Make 100 more questions in one prompt" -> questions_round2.csv.
4. Pasted both tools' responses for alignment and grading, asked for the statistical analysis.
5. Asked for the report, LinkedIn post and viva sheet.

## What the AI got wrong (and how I found out)
| # | Problem | How it was found / fixed |
|---|---|---|
| 1 | Round 1 questions were too easy: ChatGPT 3/100, Gemini 0/100, too few errors for a powerful test. | Saw the result; designed a harder Round 2. Disclosed that Round 2 was made after seeing Round 1. |
| 2 | Claude wrote answer keys from memory. One was WRONG: Inzamam-ul-Haq's ODI runs keyed 11,701, but ESPNcricinfo says 11,739 (11,701 = Pakistan-only count). This changed Gemini from 1 error to 0 and ChatGPT from 6 to 7 in Round 2. | Checked ESPNcricinfo and CricketArchive; re-graded and re-ran all analysis. Prime Minister order (Q17-20) confirmed on na.gov.pk, Dawn and Wikipedia. [Add other keys you checked.] |
| 3 | analyze.py crashed: a Wilson lower bound came out as -1e-17 and the chart rejected a negative error bar. | Traceback showed it; fixed with max(0, ...). |
| 4 | ChatGPT's numbering broke on copy-paste, so answers shifted from their question numbers. | Aligned by order and counted exactly 100 answers per tool. |
| 5 | ChatGPT answered Q1, Q2, Q15 of Round 1 correctly in small batches but wrongly in one big prompt. | Reported as a reproducibility observation, kept the single-prompt run as official data. |
| 6 | ChatGPT's Q91 (Round 2) said no 5th Governor-General (correct) but added a false claim. Gemini's Q20 added a false claim about Ayub Khan. | Graded by the pre-set rule, noted as "secondary errors". |

## How I verified numbers
- Recomputed one Wilson interval and one z-test by hand (see report, Section 3).
- [Add: re-ran analyze.py in Excel/second method? checked answer keys in sources?]
- Counted 100 answers per tool per round.

## What I did myself (be specific, you will be asked in the viva)
- [Asked the questions, copied raw responses unedited, graded, checked keys, ...]
