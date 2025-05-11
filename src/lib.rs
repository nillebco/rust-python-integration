use pyo3::prelude::*;
use pyo3::wrap_pyfunction;

pub fn fib_native(x: u8) -> u128 {
    if x == 0 {
        return 0;
    } else if x == 1 {
        return 1;
    } else {
        return fib_native(x - 1) + fib_native(x - 2);
    }
}

#[pyfunction]
pub fn fib(x: u8) -> u128 {
    fib_native(x)
}

#[pymodule]
fn fib_rs(m: &Bound<'_, PyModule>) -> PyResult<()> {
    m.add_function(wrap_pyfunction!(fib, m)?)
}
