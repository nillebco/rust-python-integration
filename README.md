# Call rust from python - an example

I was curious about how to call rust from python. So I started investigating maturin, pyo3, rustimport, ...
Maturin is kinda magical, because it hids a fair amount of headaches. However, scratching a little beyond the typical example path was useful to break things and learn how it works.

In this example I just compile a sample fibonacci implementation (not really a good one) so that it can be consumed in both Rust and Python.
I provide the sample shell scripts to reproduce the experience, and I provide a way faster implementation in pure python (just to refresh the university courses).

Have fun, hope this helps!

## comparison rustimport vs pyo3/maturin

- in pyo3/maturin you need an extra `compile`step in your workflow; in rustimport the `compile` is automated/happens transparently
- just include your rs file and `import rustimport.import_hook` and you're set
- /!\ type hinting is missing in rustimport
- a .so is dynamically generated on first execution, then incrementally re-compiled
- rustimport can be configured into depth to achieve what you need
  - `//:`
    - dependencies
    - package version
  - `//d:`
    - monitor other files to include in rebuild
  - release builds (opposed to JIT builds)
  - use in jupyter with `%rustimport`

## references

- https://pyo3.rs/v0.29.3/building-and-distribution#manual-builds
- https://github.com/PyO3/pyo3/discussions/2271
- https://github.com/PyO3/pyo3/issues/1800
- https://docs.astral.sh/uv/reference/cli/#uv-venv
- https://github.com/mityax/rustimport
