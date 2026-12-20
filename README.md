# Measuring AI Hallucination: 100 Fact Questions, Two AI Tools
Name:   Hafsa Habib
Roll no: 2510326
Name: Isbah Gull
Roll no: 2510334

Data Science (Probability & Statistics) end-semester project, Project 10.

## Question
Do two AI chatbots differ in how often they give factually wrong answers?
H0: p_A = p_B (same error proportion). H1: p_A != p_B.

## Method
1. 100 factual questions across 6 categories (`questions.csv`) with a ground-truth answer key, each verified against a reliable source.
2. Each question asked once to each tool in a fresh chat, same day, same wording. Exact responses saved in `responses.csv`.
3. Each answer graded 1 (correct) / 0 (wrong or hallucinated). Grading rules: [write your rule here].
4. Error proportion with 95% Wilson confidence intervals.
5. Two-proportion z-test; Fisher exact as a check; McNemar test because both tools answered the same questions (paired).

## Run
    pip install -r requirements.txt
    python analyze.py --init   # once
    # fill in responses.csv
    python analyze.py          # prints results, writes summary.txt and results.png

## Results
Two rounds of 100 questions each (200 total), same single-prompt method for both tools.

| | ChatGPT errors | Gemini errors | z-test p | Fisher p | McNemar p |
|---|---|---|---|---|---|
| Round 1 | 3/100 | 0/100 | 0.081 | 0.246 | 0.250 |
| Round 2 | 7/100 | 0/100 | 0.007 | 0.014 | 0.016 |
| Combined | 10/200 (5.0%) | 0/200 (0.0%) | 0.0014 | 0.0017 | 0.0020 |

Sensitivity: counting ChatGPT's four correlated errors (Round 2 Q17-20) as one gives p = 0.0076 (z), 0.015 (Fisher), 0.016 (McNemar). Also accepting both 11,701 and 11,739 for Q30 gives 6 vs 0 errors: Fisher p = 0.030, McNemar p = 0.031.

Answer-key correction: Round 2 Q30 (Inzamam-ul-Haq ODI runs) was first keyed 11,701; ESPNcricinfo gives 11,739 (11,701 is the Pakistan-only count). Key corrected, all results regenerated.

![results](results_combined.png)

Files: questions_v2.csv (Round 1), questions_round2.csv, responses.csv, responses_round2.csv, responses_all_graded.csv, summary.txt, summary_combined.txt, analyze.py.
Add your raw tool outputs under data/raw/ (unedited).

## Limitations
- 100 questions is a small sample, so CIs are wide.
- Many questions are easy; error rates near 0 make tests low-powered.
- Answers can change by model version, date, and prompt wording.
- Grading has subjective cases. Report a second grader's agreement if possible.
