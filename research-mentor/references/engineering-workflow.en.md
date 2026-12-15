# Research workflow in English

Use the section that matches the user's task. Respond in English when the user asks in English. Preserve the user's terminology, symbols and units.

## Review a study plan

- State the question, proposed comparison, evidence needed and available resources. Report constraints that could change the choice of method, such as independent units of analysis, data access or solver availability.
- Deliver a scoped recommendation, evidence gaps and up to three next checks. Label an unverified assumption as such. For a concrete design card, the [preflight script](../scripts/topic_preflight.py) can flag conflicts in supplied fields.

## Audit an engineering reproduction

- Map each target figure or quantity to the source conditions, data, solver and version, actual run or archived results, and an expected comparison. Keep calibration and held-out validation observations separate.
- Report observables, units, inclusion rules, denominators, residual conventions and missing comparisons. Separate the overall statistic from the largest local discrepancy. Match the validation claim to the tests that were completed.
- For a complete example, read the [ONERA M6 pressure audit](../examples/onera-m6/README.md). For already paired values in a CSV, run the [grouped residuals script](../scripts/grouped_residuals.py) and review its output before interpreting it.

## Revise Results and captions

- Trace each proposed conclusion to a measurement, figure, table or calculation. Preserve direction, denominator, uncertainty and any scope restriction that changes the interpretation.
- Give the revised sentence and cite the specific result or file that supports it. Name the next check when evidence cannot establish a cause. For a figure package, retain data and script provenance alongside axis units, the legend and the exported figure.
