# Linker errors on MacOS in a virtualenv

```sh
❯ cargo build --release --verbose
```

was producing linker errors on my system - because of python stdlib ambiguity (since it was present in different locations)
```sh
   Compiling fib v0.1.0 (/Users/nilleb/dev/learnrs/fib)
     Running `rustc --crate-name fib_rs --edition=2021 src/lib.rs --error-format=json --json=diagnostic-rendered-ansi,artifacts,future-incompat --diagnostic-width=198 --crate-type cdylib --crate-type rlib --emit=dep-info,link -C opt-level=3 -C embed-bitcode=no --check-cfg 'cfg(docsrs,test)' --check-cfg 'cfg(feature, values("extension-module"))' -C metadata=318bebe76fc2697d --out-dir /Users/nilleb/dev/learnrs/fib/target/aarch64-apple-darwin/release/deps --target aarch64-apple-darwin -C strip=debuginfo -L dependency=/Users/nilleb/dev/learnrs/fib/target/aarch64-apple-darwin/release/deps -L dependency=/Users/nilleb/dev/learnrs/fib/target/release/deps --extern pyo3=/Users/nilleb/dev/learnrs/fib/target/aarch64-apple-darwin/release/deps/libpyo3-44a680d992126402.rlib`
error: linking with `cc` failed: exit status: 1
  |
  = note:  "cc" "-Wl,-exported_symbols_list" "-Wl,/var/folders/55/3fj_pz0504z72ml1p4gh593c0000gn/T/rustcBZ3TNf/list" "/var/folders/55/3fj_pz0504z72ml1p4gh593c0000gn/T/rustcBZ3TNf/symbols.o" "<3 object files omitted>" "/Users/nilleb/dev/learnrs/fib/target/aarch64-apple-darwin/release/deps/{libpyo3-44a680d992126402.rlib,libcfg_if-399d23b57e6c0d57.rlib,libmemoffset-6c11bb32622a38ae.rlib,libonce_cell-a7d0f9048fed599e.rlib,libpyo3_ffi-0bc837cda405dbff.rlib,liblibc-d6038cbb09f855af.rlib,libunindent-a3244e5d30d71bc5.rlib}.rlib" "<sysroot>/lib/rustlib/aarch64-apple-darwin/lib/{libstd-*,libpanic_unwind-*,libobject-*,libmemchr-*,libaddr2line-*,libgimli-*,librustc_demangle-*,libstd_detect-*,libhashbrown-*,librustc_std_workspace_alloc-*,libminiz_oxide-*,libadler2-*,libunwind-*,libcfg_if-*,liblibc-*,liballoc-*,librustc_std_workspace_core-*,libcore-*,libcompiler_builtins-*}.rlib" "-liconv" "-lSystem" "-lc" "-lm" "-arch" "arm64" "-mmacosx-version-min=15.4.1" "-o" "/Users/nilleb/dev/learnrs/fib/target/aarch64-apple-darwin/release/deps/libfib_rs.dylib" "-Wl,-dead_strip" "-dynamiclib" "-nodefaultlibs"
  [...]
          ld: symbol(s) not found for architecture arm64
          clang: error: linker command failed with exit code 1 (use -v to see invocation)
```

Under the hood Maturin executes a command like this:

```sh
env -u CARGO PYO3_ENVIRONMENT_SIGNATURE="cpython-3.12-64bit" PYO3_PYTHON="/Users/nilleb/dev/learnrs/fib/.venv/bin/python" PYTHON_SYS_EXECUTABLE="/Users/nilleb/dev/learnrs/fib/.venv/bin/python" "cargo" "build" --release "--message-format" "json-render-diagnostics" "-vv" "--manifest-path" "/Users/nilleb/dev/learnrs/fib/Cargo.toml" "--lib" "--" "-C" "link-arg=-undefined" "-C" "link-arg=dynamic_lookup" "-C" "link-args=-Wl,-install_name,@rpath/fib_rs.cpython-312-darwin.so"
```

setting the environment variables does not change much
but instead those -C arguments after the -- are vital
rust supports passing those arguments via a RUSTFLAGS env variable

```sh
RUSTFLAGS="-C link-arg=-undefined -C link-arg=dynamic_lookup -C link-args=-Wl,-install_name,@rpath/fib_rs.cpython-312-darwin.so" \
  cargo run --example rust_example
```

the sample output is

```
Basic Fibonacci calculation:
fib_native(0) = 0
fib_native(1) = 1
fib_native(2) = 1
fib_native(3) = 2
fib_native(4) = 3
fib_native(5) = 5
fib_native(6) = 8
fib_native(7) = 13
fib_native(8) = 21
fib_native(9) = 34

Performance measurement:
fib_native(30) = 832040
Time taken: 22.89175ms
```

The python cached execution takes 31.374976us
