# temp

DeeZier temporary folder management commands. By default DeeZier creates per-input
job folders under the platform-specific application data directory. Use `--temp-dir`
to override the base location for per-input sub-folders.

```text {.scrollable-code-block}
usage: DeeZier temp [-h] {clean,info} ...

positional arguments:
  {clean,info}
    clean       Clean DeeZier temp folders
    info        Show temp folder information

options:
  -h, --help    show this help message and exit
```

Examples

```bash
deezier temp info
deezier temp clean --max-age 24
```

## Examples

- Show temp folder information:

```powershell
deezier temp info
```

- Clean temp folders older than 48 hours:

```powershell
deezier temp clean --max-age 48
```
