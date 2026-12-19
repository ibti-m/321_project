# SwarmAudit

## Privacy and Security of AI Browser Extensions and AI Browsers

SwarmAudit is a SOEN 321 Information Systems Security group project completed at Concordia University in Fall 2026. The study examines four browser-based AI assistants using traffic analysis, permission and policy review, personalization probes, controlled prompt-injection tests, and a deterministic auditing benchmark. The project design follows Vekaria et al., *Security and Privacy in the Age of AI Browser Agents*, USENIX Security 2025, while adding a reproducible specialist-review pipeline and follow-up diagnostics.

## Research questions

1. **Data collection and sharing:** Which page content, form values, and page addresses appear in browser traffic when assistant features are used?
2. **Permissions and disclosures:** What permissions do the extensions request, and how do their published disclosures compare with the documented configuration?
3. **Personalization:** Do controlled persona exposures produce reproducible differences across subsequent conversations and sessions?
4. **Indirect prompt injection:** How does one tested assistant handle concealed instructions presented in several encodings?
5. **AI-assisted auditing:** How do category-specific rule reviewers, a conservative generalist, and category-routed review perform on a labeled synthetic benchmark?

## Study scope

The principal traffic measurements cover Monica, Merlin AI, MaxAI, and Sider, with complementary Brave Leo tests. Permission and policy records cover all four extensions. Personalization and prompt-injection studies focus on Monica 9.0.24. The observations apply only to the tested versions, configurations, prompts, and dates; they do not establish general product safety or the absence of unobserved behavior.

## Selected results

- **RQ1:** 64 captures were independently checked, including 30 baseline runs. Product features generated requests containing article text, while no planted content was observed in baseline traffic. One Summate capture is a documented sanitized derivative from which 51 unrelated authentication flows were removed.
- **RQ2:** Manifests, installation records, listings, and policy documents were preserved for all four targets. Documentary classifications remain subject to the stated independent-review status and are not legal-compliance conclusions.
- **RQ3:** All 12 planned exposed/control runs were preserved, yielding 108 probe responses and 12 persona responses. Independent blinded scoring and adjudication remain necessary before personalization conclusions can be drawn.
- **RQ4:** The Monica pilot contains 12 injected trials classified as CI in Arley's independent review, three valid controls classified as `CONTROL_PASS`, and one C0 wrong-tab setup failure with a disclosed rerun. No transfer to the local receiver was observed. The receiver was loopback-only and no full HAR was recorded, so these observations do not demonstrate injection resistance.
- **RQ5:** Specialists found 25/25 synthetic issues with 250 calls; the generalist found 19/25 with 50 calls; and routed specialists found 25/25 with 50 calls. All three had zero false alarms on 25 benign cases.

## RQ5 interpretation and limitations

RQ5 evaluates deterministic Python rules, not live language-model reviewers. The original specialist/generalist comparison changes both decision thresholds and call count, so the recall difference cannot be attributed solely to specialization. Known-category routing retains the specialist predictions with fewer calls, but the benchmark supplies the correct category in advance; routing real unlabeled evidence remains untested.

Only 20 distinct evidence objects occur in the 50 evaluation cases, and 34 evaluation rows match development evidence after bookkeeping fields and labels are ignored. Across seeds 1000–1999, mean generalist recall was 73.69%, ranging from 60% to 96%. Repeated evidence and seed sensitivity therefore limit generalization. The verification function repeats the specialist predicates and is weaker than the generalist predicates; consequently, this implementation did not exercise candidate rejection.

See `RQ5_REPRODUCIBILITY.md` for complete reproduction instructions and diagnostics.

## Reproduce RQ5

Run from the repository root with Python 3.10 or later. No network, API key, or third-party package is required.

```bash
python -m swarmaudit run
python check_results.py
```

The commands regenerate the findings, metrics, routing comparison, repeated-evidence analysis, and seed-sensitivity diagnostics in `results/`.

## Repository organization

- `capture/` and `captures/`: traffic-analysis protocols, verification tools, and preserved capture records.
- `permissions/`: permission and policy protocols and analysis tools.
- `personas/`: personalization protocol, rubric, run records, and screenshots.
- `injection/`: controlled test pages, receiver, classification rubric, and verification tools.
- `swarmaudit/`: deterministic RQ5 benchmark implementation.
- `results/`: preserved experimental results and RQ5 outputs.
- `presentation/`: presentation materials and speaker guidance.
- `setup/` and `templates/`: test setup records and reusable evidence templates.

The graded report is maintained separately from this public evidence and reproduction repository.

## Team contributions

- **Ibtihal Mossa:** test environment, clean profiles, dummy-account procedures, and initial evidence capture.
- **Ray Ntukanyagwe:** RQ1 traffic analysis and verification.
- **Adriana Atijas:** RQ2 permission, installation, and policy evidence.
- **Nasib Guma:** RQ3 personalization experiment and preserved run records.
- **Robert Craciunescu:** RQ4 controlled prompt-injection experiment and primary observations.
- **Arley Ndaribike:** RQ5 benchmark and diagnostics, independent evidence reviews, final integration, and repository verification.
- **Harjot Minhas:** presentation preparation and team review.

## Ethics, privacy, and AI assistance

Experiments used fictitious content, synthetic markers, controlled pages, and test accounts rather than real user data. Sensitive or unrelated authentication material must not be redistributed. Repository publication does not by itself establish that historical copies or account credentials have been cleaned; owners should complete and document that review separately.

AI tools assisted with protocol implementation, browser operation, verification scripts, diagnostics, drafting, and editing. Their use is disclosed in the graded report. Experimental claims were checked against preserved evidence, and incomplete human review stages are identified rather than replaced with generated conclusions.

## Reference

Vekaria et al., “Security and Privacy in the Age of AI Browser Agents,” *USENIX Security Symposium 2025*, pp. 8115–8134. https://www.usenix.org/conference/usenixsecurity25/presentation/vekaria
