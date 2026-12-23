# About this build

This documentation was built on **2026-12-23 18:50 UTC** from commit 42d671f on branch master, for **embody 0.1.13** (from pyproject.toml).

#### NOTE
Nothing suggests a mismatch: the tree was clean at the commit above, and the documented version is the one on PyPI.

## Source

|                     |                                          |
|---------------------|------------------------------------------|
| Commit              | 42d671f734b170566264d2e2767ddbd525f9d0a3 |
| Branch              | master                                   |
| Tags at this commit | 0.1.13                                   |
| Working tree        | clean                                    |
| Remote              | https://github.com/i2mint/embody         |

## Continuous integration

|              |                                                                               |
|--------------|-------------------------------------------------------------------------------|
| Repository   | i2mint/embody                                                                 |
| Run          | 51411081704                                                                   |
| Ref          | refs/heads/master                                                             |
| Event commit | 660cb55d7ae155e77e785d03c3091c57e69fcd76 (in the history of the built commit) |

## Tools

|          |         |
|----------|---------|
| epythet  | 0.2.32  |
| Sphinx   | 9.1.1   |
| docutils | 0.22.4  |
| Python   | 3.12.16 |

## Configuration as resolved

|               |                           |
|---------------|---------------------------|
| theme         | auto (Sphinx theme furo)  |
| accent        | #694191                   |
| api_generator | autosummary               |
| ignore        | tests/, scrap/, examples/ |
| agent_outputs | true                      |
| aggregates    | md                        |
| ai_artifacts  | true                      |

## Package on PyPI

Latest release: 0.1.13, the same as the documented version.

## Reproduce

```bash
git clone https://github.com/i2mint/embody && cd embody
git checkout 42d671f734b170566264d2e2767ddbd525f9d0a3
pip install "epythet==0.2.32"
epythet quickstart . --ignore tests/ scrap/ examples/
```

The same data, for machines: build_info.json (schema version 1).
