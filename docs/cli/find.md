# find

```text {.scrollable-code-block}
usage: DeeZier find [-h] [-n] INPUT [INPUT ...]

positional arguments:
  INPUT       Input file paths or directories

options:
  -h, --help  show this help message and exit
  -n, --name  Only display names instead of full paths.
```

Examples

```bash
deezier find "**/*.mkv"
deezier find -n "**/*.mkv"
```

## Examples

- Find audio files in a folder (full paths):

```powershell
deezier find "C:\\media\\album\\"
```

- Only show filenames (no full path):

```powershell
deezier find -n "C:\\media\\album\\"
```
