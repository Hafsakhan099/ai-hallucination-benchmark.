# Viva prep: questions you may be asked

1. H0 and H1? H0: p_ChatGPT = p_Gemini (same error proportion). H1: they differ (two-sided).
2. Why a Wilson interval, not p +/- 1.96*SE? Gemini had 0 errors; the Wald interval collapses to a single point (0, 0). Wilson stays valid: Gemini 0/200 -> (0.000, 0.019). (Quick check: "rule of three" 3/200 = 1.5%.)
3. Hand-calc Wilson for ChatGPT 10/200: p=0.05, z=1.96. centre=(p+z^2/2n)/(1+z^2/n)=0.0585; half=z*sqrt(p(1-p)/n+z^2/4n^2)/(1+z^2/n)=0.0311 -> (0.027, 0.090).
4. Two-proportion z-test: pooled p=(10+0)/400=0.025; SE=sqrt(0.025*0.975*(1/200+1/200))=0.0156; z=(0.050-0.000)/0.0156=3.20; p=0.0014.
5. Why also Fisher's exact test? Counts are small (cells < 10), so the normal approximation is weak.
6. Why McNemar? Both tools answered the same questions: paired data. Only discordant pairs matter: 10 (only ChatGPT wrong) vs 0. Exact p = 2*(1/2)^10 = 0.002.
7. Which assumption is violated? Independence: Q17-20 (Prime Minister numbering) are one off-by-one mistake. Counting it once: z p=0.0076, Fisher p=0.015, McNemar p=0.016. Also accepting both 11,701 and 11,739 for Q30: 6 vs 0, Fisher p=0.030, McNemar p=0.031.
8. Why is the sample not random? We chose the questions, and Round 2 was designed after seeing Round 1. Results describe these questions, not "all facts".
9. What does "reject H0" mean here? The error proportions are unlikely to be equal given our data. It is not proof that Gemini is always better.
10. How were false-premise questions graded? Rule fixed before grading: correct only if the AI says the thing does not exist.
11. One answer key was wrong. What happened? Q30 (Round 2): Inzamam-ul-Haq's ODI runs were keyed 11,701 from memory. ESPNcricinfo says 11,739 (11,701 = Pakistan-only count). Corrected key, regraded, re-ran everything, and showed a sensitivity check accepting both.
12. What would you do with more time? More questions, several runs per question (answers vary), blind grading by two people with a kappa, keys verified by a second person.
13. Sources for your keys? [ESPNcricinfo, na.gov.pk, Dawn, Wikipedia: be ready to say which question each covered.]
