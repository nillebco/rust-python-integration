use fib_rs::fib_native;
use std::time::Instant;

fn main() {
    // Basic usage
    println!("Basic Fibonacci calculation:");
    for n in 0..10 {
        println!("fib_native({}) = {}", n, fib_native(n));
    }

    // Performance measurement
    println!("\nPerformance measurement:");
    let n = 30;
    let start = Instant::now();
    let result = fib_native(n);
    let duration = start.elapsed();
    println!("fib_native({}) = {}", n, result);
    println!("Time taken: {:?}", duration);
} 