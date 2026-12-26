# OrbitLink

A fast, dependency-free local HTML link checker. It scans a directory, extracts page links, and reports broken local targets.

```powershell
python -m pip install -e .
orbitlink C:\Website
orbitlink C:\Website --json
```

It is read-only and does not send network requests.
