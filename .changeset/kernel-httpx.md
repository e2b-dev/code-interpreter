---
'@e2b/code-interpreter-template': patch
---

Pin httpx 0.28.1 in the kernel's Python environment. It came in only through weasel, and weasel 1.1.0 depends on httpx2 instead, so `import httpx` stopped working in the sandbox.
