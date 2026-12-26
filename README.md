# raan-j2-rate

A first-order estimate of secular right-ascension-of-ascending-node precession from the central body’s J₂ term.

## How it works

The implementation uses the averaged expression −(3/2) J₂ n (R/a)² cos(i)/(1 − e²)², with n = sqrt(μ/a³). Inclination is in radians; the result is radians per second.

## Try it

From the repository root in PowerShell:

```powershell
$env:PYTHONPATH = "src"
py -m raan_j2_rate "{"a_m":7000000,"eccentricity":0.01,"inclination_rad":1.7}"
```

The example is a reference calculation, not a measurement. The public function can also be imported directly from the package shown in `src/`.

## Check the code

```powershell
py -m unittest discover -s tests -v
```

The tests cover reference values and input checks. They are useful regression checks, not evidence that every physical condition or input range has been validated.

## Scope and limitations

The default μ, J₂, and radius are Earth values. This is a first-order secular estimate, not an orbit propagator; it omits higher harmonics, third-body effects, drag, and short-period terms.

## Development note

AI assistance contributed to parts of the implementation, tests, and documentation. This is an experimental educational project; review the code and assumptions before relying on it. The repository license is in [LICENSE](LICENSE).
