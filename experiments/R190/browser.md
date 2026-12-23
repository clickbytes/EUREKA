# R190 · Offline chapter checks

Tested with Chromium 155.0.8059.79 on 2026-12-23. The CLI used a loopback copy of the standalone HTML and a separate local file check. No remote service supplies formulas or graph data.

## Reproduce the reader checks

1. Download [the atlas](https://raw.githubusercontent.com/clickbytes/EUREKA/main/atlas/sto.html) and open it locally at R190/F05. Confirm the graph loads with a temperature ratio of 1 at each end. At d = 0.5 the quadratic control gives X = 1 and Y = 9/8.
2. Select the amplitude control and press Home. Use Arrow Right to step from −0.8 to 0.8 in tenths under both response laws. In each state confirm X = 1, check Y against the values below and compare the quarter-time temperature with 1+d. Reversing d preserves the counts. At d = 0 only the quadratic response forces constancy in the specified comparison.
3. Print preview must retain the selected d and response, with the controls themselves hidden. Returning to screen mode restores the controls. Open the hidden wait calculation in R190/F04 by searching for the step.
4. Use the chapter index to reach all 105 steps and the sources. Test Ctrl/⌘ K, Enter, Escape, separate v and V searches, the R177/F05 collapsed explanation and the R183/F03 wall control. At λ = 0.5, 1, 2 the displayed wall values are 1.1111, 0.5000 and 0.6250.

## Exact displayed Y values

| Absolute d | Quadratic | Affine |
|---|---:|---:|
| 0 | 1 | 1 |
| 0.1 | 201/200 | 1 |
| 0.2 | 51/50 | 1 |
| 0.3 | 209/200 | 1 |
| 0.4 | 27/25 | 1 |
| 0.5 | 9/8 | 1 |
| 0.6 | 59/50 | 1 |
| 0.7 | 249/200 | 1 |
| 0.8 | 33/25 | 1 |

The browser displays reduced fractions from integer tenths. The curves are drawings of explicit functions. No quadrature of the drawing supplies an observation.

## Results

The keyboard replay checked all 34 settings at widths 320, 390, 768 and 1280 px. Both print captions retained their settings. An early narrow preview left a power on its own line. The final grouping keeps the exponent with the base. During a resize check, browser reload initially restored an earlier scroll location. Fresh direct links with a wait for the requested chapter label passed.

The navigation replay visited all 106 targets at widths 320, 375, 390, 768, 1280 and 1920 px, with the document matching the viewport width each time. The standalone file loaded with external hostname resolution disabled. All 21 chapters, 105 steps and 171 equation blocks were present. The old DOM IDs were retained. These checks cover rendering and selected behavior. The physical assumptions require separate review.

## Public branch replay

The files downloaded for branch commit eee2f8a matched the recorded local hashes. The local HTML opened in Firefox 153.5.0esr as well. A 390-pixel-wide preview of the public copy showed the R190/F05 controls and the default quadratic response Y = 9/8. The first top-level Firefox screenshot captured the page origin. Viewing the same local file in a narrow frame showed the requested chapter directly.

A separate extraction of the committed P099 TeX source and shared style was compiled with the cached Tectonic bundle. Poppler at 120 dpi produced pixel-identical pages for the rebuilt PDF and the public download on all seven pages. This compares visible rendering only.
