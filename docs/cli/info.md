# info

```text {.scrollable-code-block}
usage: DeeZier info [-h] INPUT [INPUT ...]

positional arguments:
  INPUT       Input file paths or directories

options:
  -h, --help  show this help message and exit
```

Examples

```bash
deezier info input.mkv
deezier info *.mkv
```

## Examples

- Inspect a single file:

```powershell
deezier info "C:\\media\\song.wav"
```

- Inspect multiple files:

```powershell
deezier info "C:\\media\\album\\*"
```
