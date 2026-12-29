# Usage

### Core commands

- `deezier encode <format>` — encode to dd, ddp, ddp-bluray, atmos, ac4
- `deezier info <file>` — analyze audio tracks
- `deezier find <glob>` — find files using glob patterns
- `deezier config` — manage configuration
- `deezier temp` — temp folder management

### Global options

`--config`, `--log-level`, `--log-to-file`, `--no-progress-bars`, `--version`

Examples

```bash
# Encode to DDP (smart defaults)
deezier encode ddp input.mkv

# Use preset
deezier encode preset --name streaming_ddp input.mkv

# Batch encode
deezier --log-to-file encode ddp --max-parallel 4 *.mkv

# Inspect tracks
deezier info input.mkv
```

### Power management

DeeZier prevents automatic system sleep and hibernation while an encode is in
progress. The display can still turn off normally. Pass `--allow-sleep`, or set
`allow_sleep = true` under `[global_defaults]`, to disable this behavior.

### Track selection

Use `--track-index` with `N`, `a:N` or `s:N` (stream index) to pick which audio to encode. See the `Track Selection` section in the original README for details.

Temp management

```bash
deezier temp info
deezier temp clean --max-age 24
```

### Notes on temp directories

Deezier creates per-job temporary directories under the configured temp base. By default
`--keep-temp` is false and each run uses a short unique per-run directory so concurrent
runs of the same file/track won't collide and can be removed automatically. When `--keep-temp`
is enabled, Deezier uses a stable per-track directory (useful for inspection or caching) but
this directory may be shared between runs of the same track and is not automatically removed.
