---
'@e2b/code-interpreter-template': patch
---

Clean up a context whose working directory cannot be set instead of leaving it registered, and report the failure to the caller as an error.
