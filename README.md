# Call rust from python - an example

I was curious about how to call rust from python. So I started investigating maturin, pyo3, rustimport, ...
Maturin is kinda magical, because it hids a fair amount of headaches. However, scratching a little beyond the typical example path was useful to break things and learn how it works.

In this example I just compile a sample fibonacci implementation (not really a good one) so that it can be consumed in both Rust and Python.
I provide the sample shell scripts to reproduce the experience, and I provide a way faster implementation in pure python (just to refresh the university courses).

Have fun, hope this helps!
