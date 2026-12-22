# Anonymous score replay

Run python reproduce.py with NumPy installed. No GPU, model files, network requests or external paths are needed. The checked runtime is Python 3.14 and NumPy 2.5. The script is designed to be run with assertions enabled. The bootstrap is deterministic. Numeric roundoff near decision thresholds can depend on the linear algebra library.

## Coverage

The files support the paper's strict switching diagnostic at the supplied marker for all three models, the fixed-response example for Gemma on its direct step, the two-target matched-observation comparisons, the Qwen3-4B rail margin decomposition and the fresh-table four-target comparisons. The included arrays come from recorded experiments. The script does not run new model inference.

## Candidate arrays

Each NPZ contains numeric arrays only. Keys beginning with cal_ are from the earlier calibration split. Unprefixed scores and labels are from separate scoring tables. The filename gives model (4b and 8b denote Qwen3, gemma denotes Gemma-3-4B-it), domain (train is Rail and item is Storage), and position (first is direct, second is after supplying the marker).
- scores and cal_scores have axes [condition before/after, base table, layout, state, cache, letter]. The final axis is A through D.
- labels and cal_labels have axes [base table, layout, prompt]. Values 0 through 3 are the correct answer indices.
- ids gives the token ID used to break a tie for each candidate.
- beta is the archived coefficient for the auxiliary score forecast. It is not used by the matched-observation comparison.

## Fresh-table counts

Each CSV row is one base table. The first two columns give positive and negative sample counts after the initial-hit filter. For each frozen classifier the next two columns give true positives and true negatives. Tables are resampled intact. The paired analysis computes the difference for every shared bootstrap draw, then uses the 2.5th and 97.5th percentiles.

## Scope

This is a score-level supplement. It omits model weights, raw prompts, inference code, reader training data, source documents, and token-level generation traces. The new-target confirmation uses archived predictions aggregated by base table, so it verifies the scoring and uncertainty calculation without refitting the frozen classifiers. Full model-level reproduction and independent data collection are outside this package.
