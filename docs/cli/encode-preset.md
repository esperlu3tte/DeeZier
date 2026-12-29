# deezier encode preset

Encode using a named preset. The preset contains format and option defaults. Use `deezier config list-presets` to list available presets.

Example:

```
deezier encode preset MyPreset --output ./out
```

## Examples

- List available presets and encode using one:

```bash
deezier config list-presets
deezier encode preset web-128 "C:\\media\\track1.wav"
```

- Use a preset and override bitrate:

```bash
deezier encode preset web-128 --bitrate 128 "C:\\media\\track1.wav"
```
