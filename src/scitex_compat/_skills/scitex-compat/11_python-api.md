---
description: |
  [TOPIC] Python API
  [DETAILS] Public symbols (deprecated, notify, notify_async) with signatures.
tags: [scitex-compat-python-api]
---

<!-- 02_python-api.md -->

# scitex-compat — Python API

All public symbols are in `scitex_compat.__all__`:

| Symbol | Kind | One-liner |
|--------|------|-----------|
| `deprecated` | decorator factory | Mark a function deprecated; warns on call. |
| `notify` | function | Deprecated alias for `scitex_notification.alert`. |
| `notify_async` | coroutine function | Deprecated alias for `scitex_notification.alert_async`. |

## Signatures

```python
deprecated(reason: str | None = None, forward_to: str | None = None) -> Callable[[Callable], Callable]
notify(*args, **kwargs) -> Any
async notify_async(*args, **kwargs) -> Any
```

`notify` / `notify_async` try to import `scitex_notification` lazily; if the
dependency is missing they emit a `RuntimeWarning` and return `None` rather
than raising, so scripts that import them always succeed.
