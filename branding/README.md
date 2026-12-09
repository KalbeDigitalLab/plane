# Kalbe branding for Plane (`kalbe/*` branches)

Source assets for the Kalbe white-label build of Plane CE. Deployment plan:
`ocp-deployment-cdt/production/plane/PLAN.md`.

| File | What |
|---|---|
| `kalbe-logo-source.png` | Original Kalbe logo, 1280×578 PNG (raster source for icons) |
| `kalbe-lockup.svg` | Vector trace: mark + "KALBE" wordmark, black text (light backgrounds) |
| `kalbe-lockup-dark.svg` | Same, white text (dark backgrounds) |
| `kalbe-mark.svg` | Mark only (the two figures), no text |

Brand values: product name **Kalbe Plane**; colours dark green `#076535` (primary), light green `#87BD40`.

Each branding change is one commit on `kalbe/<version>`, so it can be cherry-picked onto the next
upstream tag. Plane's copyright and AGPL-3.0 licence notices are kept unchanged.

## Regenerating raster assets

`gen_assets.py` rebuilds every favicon, app icon, loading spinner GIF, the "instance not ready"
graphics, `og-image.png` and the backend email `Logo.png` from `kalbe-logo-source.png`
(it only overwrites files that already exist upstream):

```bash
python3 -m venv /tmp/brand-venv && /tmp/brand-venv/bin/pip install pillow
/tmp/brand-venv/bin/python -I branding/gen_assets.py .
```
