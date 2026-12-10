# artifacts

- `lp/screenshots/final/`: landing page (`site/`) screenshots
- `promo/final-promo.mp4`: promo video; `promo/source/` renders it, `promo/assets/` holds what `stage.html` loads

```sh
python3 artifacts/promo/source/generate_audio.py artifacts/promo/assets/soundtrack.wav
node artifacts/promo/source/render.mjs artifacts/promo/final-promo.mp4 artifacts/promo/previews/v4 60
```

`render.mjs` needs Playwright with Chrome and `ffmpeg`.
