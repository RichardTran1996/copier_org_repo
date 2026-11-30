# copier_org_repo

Proof-of-concept development repo. The `tools/` folder is kept in sync with
[copier_template](https://github.com/RichardTran1996/copier_template) via copier.

```powershell
uv sync
uv run pytest
uvx copier update --trust   # pull template changes into tools/
```
