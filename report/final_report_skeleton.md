# Final Report Skeleton (WP7 — verification & integration)

> Every owner writes their section. Placeholders [ ] are filled ONLY from
> verified evidence bundles. Statuses: confirmed in tested conditions /
> inconclusive / not observed in tested conditions / not applicable.

1. **Introduction** — problem, why it matters, summary of approach.
2. **Background** — Vekaria et al. [1]; Grok encoded-injection case [2]; our gap.
3. **Methodology**
   - 3.1 Targets: [products, versions, tiers, dates]
   - 3.2 Environment & run protocol (WP1): [VM, proxy, run IDs, #runs]
   - 3.3 Evidence bundles & scrubbing
   - 3.4 SwarmAudit pipeline & verification stage (Arley)
4. **Results**
   - 4.1 RQ1 data collection (Ray): table — product × destination × data type ×
     baseline/invoked × runs showing marker transmission / runs attempted
   - 4.2 RQ2 permissions & disclosure (owner): permission matrix + gaps table
   - 4.3 RQ3 personalization (Nasib): persona vs control scores, per session type
   - 4.4 RQ4 injection (owner): outcome matrix — encoding × product × status
     (answer_deviation / attempted_transmission / confirmed_exfiltration / resisted)
   - 4.5 RQ5 swarm vs generalist (Arley): precision/recall/FP/cost table from
     `results/metrics.json` + per-category recall
5. **Discussion** — comparison with [1]; what improved/extended; implications.
6. **Limitations** — versions, visibility limits, model variability, sample size.
7. **Ethics & disclosure** — dummy accounts, Menlo principles, vendor contact
   status, AI-use disclosure statement.
8. **Conclusion**
9. **References** — [1] Vekaria et al. 2025; [2] Goodin 2026; product policies.
10. **Appendix** — run log, evidence bundle index, pipeline usage instructions.

## Verification sign-off rule

A result enters Section 4 only when:
- its evidence bundle exists and passes the pipeline's verification stage, AND
- a second member (not the owner) reproduced or re-checked it, AND
- it is labeled with the correct status and the number of runs.
