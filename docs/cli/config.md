# config

```text {.scrollable-code-block}
usage: DeeZier config [-h] {generate,info,validate,list-presets} ...

positional arguments:
  {generate,info,validate,list-presets}
    generate            Generate configuration file
    info                Show configuration information
    validate            Validate configuration file
    list-presets        List available presets

options:
  -h, --help            show this help message and exit
```

Examples

```bash
deezier config generate
deezier config info
deezier config validate my-config.toml
deezier config list-presets
```

DeeZier reads `deezier-conf.toml`. The DeeZy-era `deezy-conf.toml` is still
accepted as a transitional alias — in the current folder, beside the
executable, and in the old `deezy` user config folder — and loading one logs
an info line pointing at the rename.
