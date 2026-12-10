# RQ1: integrated report and slide source

Ray's RQ1 text is now integrated in the canonical files:

- `report/final_report_draft.md`, Section 4.1
- `presentation/slides.md`, Slide 5

The detailed results and limitations remain in `capture/RQ1_RESULTS.md`.
Generated tables are under `results/rq1/` and can be reproduced with:

```bash
python capture/verify_rq1.py
```

All 64 logged runs were re-checked. Arley independently reproduced the CSV
outputs after evidence cleanup. One Summate ASK capture is a documented
sanitized derivative. The 51 removed university/Microsoft authentication flows
contained no planted RQ1 content. Summate ASK mean requests changed from 119.3
to 102.3; no content-transmission finding changed.

See `captures/EXTC_20261126_ASK_T3.sanitization.json` for hashes, removed-host
counts, the account-action requirement, and the warning that earlier Git history
still contains the original capture until the repository owner purges it.
