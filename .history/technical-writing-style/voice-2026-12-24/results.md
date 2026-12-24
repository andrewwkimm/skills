# Proxy features, group means (per document)

Per 100 sentences unless the name says 100w (per 100 words). Human corpus: Graham (talk, useful, words), Pike (errors-are-values, less-is-more), Carmack .plan 1998, Google SRE example postmortem, GitLab 2017-01-31 postmortem, Cloudflare 2019-07-02 postmortem, Cox go env proposal. Generated: eval prompts P1 to P6, Dec 24 2026, Claude Opus 5.5 and Sonnet 5.5 via `opencode run`.

| metric | H essays | H work | bare opus | bare sonnet | skill opus | skill sonnet | human-ized opus | human-ized sonnet | ctx+skill | blind Dec10 |
|---|---|---|---|---|---|---|---|---|---|---|
| docs | 6 | 4 | 6 | 6 | 7 | 7 | 3 | 3 | 2 | 10 |
| sent_mean | 16.4 | 18.4 | 14.8 | 13.4 | 16.8 | 16.0 | 14.0 | 15.2 | 18.5 | 18.1 |
| sent_cv | 0.6 | 1.2 | 0.6 | 0.6 | 0.4 | 0.4 | 0.5 | 0.4 | 0.4 | 0.4 |
| pct_le8 | 19.7 | 25.0 | 20.2 | 26.9 | 14.8 | 14.2 | 19.0 | 18.1 | 10.5 | 8.9 |
| pct_ge30 | 8.9 | 10.2 | 2.2 | 1.5 | 3.9 | 4.2 | 1.1 | 0.0 | 9.1 | 11.3 |
| commas_100w | 4.9 | 3.9 | 5.0 | 4.7 | 4.5 | 5.3 | 5.0 | 5.3 | 4.1 | 4.2 |
| comma_so_100s | 1.9 | 1.1 | 7.1 | 6.0 | 7.3 | 11.3 | 6.7 | 12.1 | 11.0 | 4.5 |
| comma_and_100s | 9.6 | 5.9 | 9.3 | 5.5 | 17.2 | 17.7 | 20.6 | 20.1 | 29.2 | 14.3 |
| because_100s | 3.7 | 1.9 | 3.3 | 3.5 | 4.4 | 2.4 | 2.3 | 4.0 | 8.6 | 12.1 |
| loose_2clause_pct | 9.5 | 6.7 | 13.4 | 9.7 | 20.7 | 20.5 | 18.1 | 26.0 | 33.5 | 15.2 |
| subord_open_pct | 14.7 | 13.3 | 13.2 | 13.2 | 9.7 | 11.1 | 17.0 | 14.8 | 6.2 | 10.6 |
| nominal_100w | 2.5 | 3.7 | 1.4 | 1.3 | 1.2 | 1.1 | 1.0 | 1.3 | 0.8 | 1.0 |
| contractions_100w | 3.0 | 0.3 | 1.8 | 1.4 | 1.2 | 0.9 | 2.7 | 1.7 | 1.1 | 0.9 |
| semicolon_100s | 1.3 | 1.6 | 1.5 | 0.0 | 0.0 | 0.0 | 3.2 | 0.0 | 0.0 | 2.3 |
| parens_100s | 10.7 | 19.4 | 2.8 | 2.1 | 2.7 | 4.4 | 2.3 | 0.0 | 0.0 | 3.4 |
| mtld | 91.1 | 78.5 | 95.5 | 106.6 | 79.9 | 90.6 | 108.9 | 93.8 | 99.2 | 95.5 |
