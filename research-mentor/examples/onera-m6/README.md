# ONERA M6 wing pressure-coefficient audit

Compare saved SU2 pressure predictions with published wind-tunnel measurements and find which span station contributes most to the discrepancy. The audit runs with Python 3.10+ and the standard library.

## Run the example

From this directory, run:

```sh
python verify.py --output report.json
```

Use `python3` where that is your Python launcher. The script downloads the [Test 2308 table](https://www.grc.nasa.gov/www/wind/valid/m6wing/ONERAb114.tec) from NASA Glenn and verifies its SHA-256. For an offline run with a saved copy, use `python verify.py --experiment ONERAb114.tec --output report.json`. Omit `--output` for the table alone, or choose a new filename for a second report.

## Read the results

| Statistic | Expected result |
| --- | ---: |
| Paired wind-tunnel measurements | 270 of 271 |
| Overall Cp RMSE | 0.15165 |
| Overall Cp MAE | 0.07881 |
| Points at y/b = 0.99 | 45 |
| Cp RMSE at y/b = 0.99 | 0.32304 |
| Share of summed squared residuals at y/b = 0.99 | 75.63% |

The leading-edge measurement at y/b = 0.80 and x/c = 0 has z/L = 0. The original pairing rule uses the sign of z to identify the side, so this point remains unpaired. The 75.63% share applies to this sample of measurement locations. It is a share of squared residuals, with one equal weight per paired point.

## Try it with Research Mentor

After installing Research Mentor, open a new session in the project and provide the path to your `report.json`.

> Use Research Mentor to review my ONERA M6 pressure audit. Explain the pairing coverage and the largest spanwise discrepancy. Draft one evidence-based Results sentence and specify two checks that could distinguish the effect of section registration from the effect of mesh resolution. Use the supplied report for numerical values.

A Results sentence supported by the audit is: “Across 270 paired pressure measurements, the Cp RMSE was 0.152. The section at y/b = 0.99 had the largest RMSE, 0.323 across 45 measurements.” To investigate the cause, first review section registration against the archived field, then repeat the same pairing on systematically refined meshes. The comparison uses previously sampled flow results. Solver execution, grid convergence and experimental uncertainty are outside its scope.

## Sources and pairing

- **Wind tunnel.** ONERA Test 2308, archived by the NASA Glenn NPARC Alliance. Freestream Mach 0.8395, angle of attack 3.06°, experimental Reynolds number 11.7 million. The experiment file is retrieved from the source and retains its original terms. [Case and original reference](https://www.grc.nasa.gov/www/wind/valid/m6wing/m6wing.html)
- **Saved predictions.** Research Mentor project output from SU2 8.6.0 (Windows OpenMP), 3D inviscid Euler with JST and one mesh of 108,396 points and 582,752 elements. The saved comparison used seven semispan slices, section-based chord normalization and linear interpolation within each surface's available chord range. [SU2 inviscid tutorial](https://su2code.github.io/tutorials/Inviscid_ONERAM6/)
- **Pairing in this example.** The included CSV contains the saved model predictions with span, surface and chord coordinates. The script reads the measurements independently and joins on those coordinates. The group script computes equal-weight statistics using prediction minus measurement. Both input hashes are included in the report. [Prediction table](su2_predictions.csv) · [Pairing script](verify.py) · [Group statistics script](../../scripts/grouped_residuals.py)
