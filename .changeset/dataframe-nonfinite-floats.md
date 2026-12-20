---
'@e2b/code-interpreter-template': patch
---

Write `NaN` and infinite values in displayed DataFrames as JSON `null`. Those cells used to stay as non-finite floats, and Jupyter warned that the message was not JSON compliant.
