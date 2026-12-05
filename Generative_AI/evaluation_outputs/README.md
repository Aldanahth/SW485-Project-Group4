# Evaluation outputs

- `raw_outputs.json`: the 10 generated texts used for the main evaluation (Sections 3.2 and 3.3 of the notebook), run on 4 Dec 2026 with the full student record.
- `metrics.csv`: the quantitative metrics computed from `raw_outputs.json`.
- `raw_outputs_after_mitigation.json`: the final mitigation test (Section 3.5), run on 5 Dec 2026 with the final code (allow-list, tightened prompts, reduced cluster profile and the 160-word cut).
- `raw_outputs_after_mitigation_v2.json` and `mitigation_before_after_v2.csv`: the second mitigation run, before the cluster profile was reduced and the 160-word cut was added in code. Kept because it motivated those two changes.
- `raw_outputs_after_mitigation_v1.json`: the first mitigation run, before the `student` template change. Kept because it motivated that change.
- `mitigation_before_after.csv`: the before and after table of Section 3.5.
- `raw_outputs_run1.json`: an earlier partial run (5 texts) on the new provider, made before the empty-response fix. Superseded.
- `raw_outputs_gemini.json`: the single text generated with the first provider before it became unavailable. Superseded.