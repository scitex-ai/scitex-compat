# scitex-compat

<p align="center">
  <a href="https://scitex.ai">
    <img src="docs/scitex-logo-blue-cropped.png" alt="SciTeX" width="400">
  </a>
</p>

<p align="center"><b>Backward compatibility shims and deprecation wrappers for the SciTeX ecosystem.</b></p>

<p align="center">
  <a href="https://scitex-compat.readthedocs.io/">Full Documentation</a> · <code>uv pip install scitex-compat[all]</code>
</p>

<!-- scitex-badges:start -->
<p align="center">
  <a href="https://pypi.org/project/scitex-compat/"><img src="https://img.shields.io/pypi/v/scitex-compat?label=pypi" alt="pypi"></a>
  <a href="https://pypi.org/project/scitex-compat/"><img src="https://img.shields.io/pypi/pyversions/scitex-compat?label=python" alt="python"></a>
  <a href="https://scitex-compat.readthedocs.io/en/latest/"><img src="https://img.shields.io/readthedocs/scitex-compat?label=docs" alt="docs"></a>
</p>
<p align="center">
  <a href="https://github.com/ywatanabe1989/scitex-compat/actions/workflows/ci.yml"><img src="https://img.shields.io/github/actions/workflow/status/ywatanabe1989/scitex-compat/ci.yml?branch=develop&label=tests" alt="tests"></a>
  <a href="https://github.com/ywatanabe1989/scitex-compat/actions/workflows/ci.yml"><img src="https://img.shields.io/github/actions/workflow/status/ywatanabe1989/scitex-compat/ci.yml?branch=develop&label=install-check" alt="install-check"></a>
  <a href="https://codecov.io/gh/ywatanabe1989/scitex-compat"><img src="https://img.shields.io/codecov/c/github/ywatanabe1989/scitex-compat/develop?label=cov" alt="cov"></a>
</p>
<!-- scitex-badges:end -->

---

## Problem and Solution

| # | Problem | Solution |
|---|---------|----------|
| 1 | **Silent breakage on rename** — renaming a public API breaks users with no stdlib way to say "this still works but is deprecated" | **`@deprecated` decorator** — emits `DeprecationWarning` with a `reason=` hint; optional `forward_to=` redirects the call to the replacement so old code-paths keep working transparently |
| 2 | **Stranded legacy calls** — old scripts reference functions whose home moved | **Compat shims** — `notify`, `notify_async` stay callable, forward to the new home, warn once |
| 3 | **Heavy deps in layer-0** — leaves cannot pull `numpy` just to mark an API deprecated | **Zero runtime deps** (pure stdlib). The canonical home for `@deprecated` in SciTeX — see [ADR-0001](docs/adr/0001-canonical-deprecated-decorator.md) |

## Quick Start

```python
from scitex_compat import deprecated

# 1. Warn-only form
@deprecated(reason="use new_function instead; removed in 3.0")
def old_function():
    pass

# 2. Forwarding form — redirects calls to the new location
@deprecated(reason="moved to scitex.session.start", forward_to="..session.start")
def start():
    pass
```

## Demo

```mermaid
sequenceDiagram
    participant U as user code
    participant O as old_func (deprecated)
    participant N as new_func
    participant W as warnings
    U->>O: old_func(x=1)
    O->>W: DeprecationWarning("old_func is deprecated: <reason>")
    O->>N: importlib resolves forward_to → new_func(x=1)
    N-->>U: result
    Note over U,N: One release later, old_func can be removed.
```

<p align="center"><sub><b>Figure 1.</b> Warn-then-forward: a deprecated entry point warns once and transparently redirects to its replacement.</sub></p>

## Installation

```bash
uv pip install "scitex-compat[all]"
```

Through the umbrella: `uv pip install "scitex[compat]"`. Requires Python ≥ 3.10.

<details>
<summary><b>Per-extra installs</b></summary>

<br>

| Extra | Pulls in |
|---|---|
| `dev` | `pytest`, `pytest-cov`, `scitex-dev` |
| `docs` | `sphinx`, `sphinx-rtd-theme`, `myst-parser`, `sphinx-copybutton`, `sphinx-autodoc-typehints` |

</details>

## Architecture

```mermaid
flowchart LR
    U["user code"] --> D["@deprecated decorator"]
    D -- "reason only" --> W["warnings.warn + call body"]
    D -- "forward_to set" --> F["importlib resolve target"]
    F --> W2["warnings.warn + call target"]
    W --> R["result"]
    W2 --> R
```

<p align="center"><sub><b>Figure 2.</b> One decorator, two paths: warn-only keeps the body; forwarding resolves the replacement and calls it instead.</sub></p>

`scitex-compat` is the **SSOT** (single source of truth) for the
`@deprecated` decorator across the SciTeX ecosystem. Other packages
(notably `scitex-decorators`) re-export from here, so there is exactly
one implementation to fix bugs in or extend.

See also: [`scitex-decorators` ADR-0001](https://github.com/ywatanabe1989/scitex-decorators/blob/develop/docs/adr/0001-thin-reexport-of-deprecated.md)
documenting the re-export contract from the other side.

## 1 Interfaces

<details open>
<summary><strong>Python API</strong></summary>

<br>

```python
from scitex_compat import deprecated, notify, notify_async

# Warn-only: emits DeprecationWarning, still calls the wrapped body.
@deprecated(reason="use new_func instead")
def old_func(*args, **kwargs):
    ...

# Forwarding: warning + transparent redirect via importlib.
# forward_to may be absolute ("pkg.mod.func") or relative ("..mod.func")
# resolved against the decorated function's __module__.
@deprecated(reason="moved", forward_to="scitex_other.mod.replacement")
def renamed_func(*args, **kwargs):
    ...

# Compat shims (forward to scitex.notify if installed)
notify("hello")
await notify_async("hello")
```

</details>

## Part of SciTeX

> `scitex-compat` is part of [**SciTeX**](https://scitex.ai). Install via
> the umbrella with `pip install scitex[compat]` to use as
> `scitex.compat` (Python) or `scitex compat ...` (CLI).

>Four Freedoms for Research
>
>0. The freedom to **run** your research anywhere — your machine, your terms.
>1. The freedom to **study** how every step works — from raw data to final manuscript.
>2. The freedom to **redistribute** your workflows, not just your papers.
>3. The freedom to **modify** any module and share improvements with the community.
>
>AGPL-3.0 — because we believe research infrastructure deserves the same freedoms as the software it runs on.

## License

AGPL-3.0

---

<p align="center">
  <a href="https://scitex.ai" target="_blank"><img src="docs/scitex-icon-navy-inverted.png" alt="SciTeX" width="40"/></a>
</p>
