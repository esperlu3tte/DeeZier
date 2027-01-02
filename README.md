# DeeZier

[![Build and Release](https://github.com/esperlu3tte/DeeZier/actions/workflows/release.yml/badge.svg)](https://github.com/esperlu3tte/DeeZier/actions/workflows/release.yml) [![Tests](https://github.com/esperlu3tte/DeeZier/actions/workflows/test.yml/badge.svg)](https://github.com/esperlu3tte/DeeZier/actions/workflows/test.yml) [![ruff](https://github.com/esperlu3tte/DeeZier/actions/workflows/ruff.yml/badge.svg?branch=main)](https://github.com/esperlu3tte/DeeZier/actions/workflows/ruff.yml) [![Docs](https://github.com/esperlu3tte/DeeZier/actions/workflows/mkdocs-deploy.yml/badge.svg)](https://github.com/esperlu3tte/DeeZier/actions/workflows/mkdocs-deploy.yml)

> Fork of [DeeZy](https://github.com/jessielw/DeeZy) 1.x driving DEE **>= 5.2 and < 5.7** (the versions compatible with XML-based filters).
> Ready-made container images live in [DeeZier-docker](https://github.com/esperlu3tte/DeeZier-docker).

DeeZier is a compact CLI for encoding and batch-processing audio into Dolby formats (DD, DDP, DDP-BluRay, Atmos, AC-4).

### Note

DeeZier has been tested and works perfectly on DEE **v5.2.0** and **5.2.1** (the single `dee` executable). Later releases ship as standalone per-codec encoders, which DeeZier also supports; see the installation docs for the layout and its limits.

### Documentation

- Online: https://esperlu3tte.github.io/DeeZier/

### Quick commands

- Show version: `deezier --version`
- Encode with smart defaults: `deezier encode ddp input.mkv`

### Notes

- Docs source: `docs/` — the MkDocs site contains installation, configuration, presets, and a full CLI reference.
- Project metadata and build configuration are in `pyproject.toml`.

