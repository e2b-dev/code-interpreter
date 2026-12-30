---
'@e2b/code-interpreter-template': patch
---

Report every outlier of a box in box plot chart data. Boxes with two or more outliers were returned with an empty `outliers` list. Mean markers (`showmeans=True`) inside the whiskers are no longer reported as outliers.
