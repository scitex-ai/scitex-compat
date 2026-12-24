---
description: |
  [TOPIC] Quick Start
  [DETAILS] Install, import, and usage snippets for @deprecated and notify forwarders.
tags: [scitex-compat-quick-start]
---

<!-- 01_quick-start.md -->

# scitex-compat — Quick Start

## Install

```bash
pip install scitex-compat
```

## Import

```python
import scitex_compat
```

## Mark a function deprecated

```python
from scitex_compat import deprecated

@deprecated(reason="Use my_module.new_func instead")
def old_func(x):
    return x + 1

old_func(1)  # emits DeprecationWarning, still returns 2
```

## Use the legacy notify shim

```python
from scitex_compat import notify, notify_async

# Prefer scitex_notification.alert / alert_async in new code.
notify("job done")              # DeprecationWarning; delegates to scitex_notification.alert
await notify_async("job done")  # DeprecationWarning; delegates to scitex_notification.alert_async
```

If `scitex_notification` is not installed, a `RuntimeWarning` is emitted and
`None` is returned — nothing is sent.

That is the entire public surface. For anything else, use the current
non-deprecated APIs directly.
