# About this build

This documentation was built on **2026-12-23 15:53 UTC** from commit 3dad152 on branch master, for **embody 0.1.12** (from pyproject.toml).

#### NOTE
Nothing suggests a mismatch: the tree was clean at the commit above, and the documented version is the one on PyPI.

## Source

|                     |                                          |
|---------------------|------------------------------------------|
| Commit              | 3dad1527cf13c4fe3b4a4d6ebbddc9dc8acce287 |
| Branch              | master                                   |
| Tags at this commit | 0.1.12                                   |
| Working tree        | clean                                    |
| Remote              | https://github.com/i2mint/embody         |

## Continuous integration

|              |                                                                               |
|--------------|-------------------------------------------------------------------------------|
| Repository   | i2mint/embody                                                                 |
| Run          | 51373814082                                                                   |
| Ref          | refs/heads/master                                                             |
| Event commit | c2caa21499fb11f7463893d87ab3f348fafc445e (in the history of the built commit) |

## Tools

|          |         |
|----------|---------|
| epythet  | 0.2.28  |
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

Latest release: 0.1.12, the same as the documented version.

## Reproduce

```bash
git clone https://github.com/i2mint/embody && cd embody
git checkout 3dad1527cf13c4fe3b4a4d6ebbddc9dc8acce287
pip install "epythet==0.2.28"
epythet quickstart . --ignore tests/ scrap/ examples/
```

The same data, for machines: build_info.json (schema version 1).
