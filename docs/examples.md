# Examples & Workflows

Movie encoding

```bash
deezier config generate
deezier info "Movie.Name.2023.UHD.mkv"
deezier encode preset --name bluray_atmos "Movie.Name.2023.UHD.mkv"
```

Batch TV series

```bash
deezier find "TV.Series.S01**/*.mkv"
deezier encode preset --name streaming_ddp "TV.Series.S01**/*.mkv"
```

Quality control and debugging

```bash
deezier --log-to-file encode ddp --keep-temp input.mkv
deezier temp clean --dry-run
```
