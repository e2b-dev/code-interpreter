---
'@e2b/code-interpreter-template': patch
---

Serialize `datetime.date` values in displayed DataFrames as ISO dates. Those columns used to reach Jupyter as raw `date` objects, and the kernel failed with `Can't clean for JSON`.
