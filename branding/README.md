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
