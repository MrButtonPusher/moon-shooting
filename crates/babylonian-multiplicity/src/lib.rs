#![cfg_attr(not(feature = "std"), no_std)]
#![allow(dead_code, non_snake_case, unused_parens, unused_variables)]
extern crate alloc;

#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum ComputeError {
    AddOverflow,
    MulOverflow,
    ShiftExponentTooLarge,
    ShiftOverflow,
    PowExponentTooLarge,
    PowOverflow,
    OutputTooSmall,
}

pub fn acceptance() -> bool {
    let _x_3 = 42;
    _x_3 == _x_3
}

pub fn identity(value: u64) -> u64 {
    value
}

/// Plimpton 322 Diophantine Triples (s, l, d) satisfying s^2 + l^2 = d^2
/// Indexed 1 through 15 per archaeological tablet cuneiform record.
pub const PLIMPTON_322: [(u64, u64, u64); 15] = [
    (119, 120, 169),
    (3367, 3456, 4825),
    (4601, 4800, 6649),
    (12709, 13500, 18541),
    (65, 72, 97),
    (319, 360, 481),
    (2291, 2700, 3541),
    (799, 960, 1249),
    (481, 600, 769),
    (4961, 6480, 8161),
    (45, 60, 75),
    (1679, 2400, 2929),
    (161, 240, 289),
    (1771, 2700, 3229),
    (56, 90, 106),
];

pub fn plimpton_triple(row: usize) -> Option<(u64, u64, u64)> {
    if (1..=15).contains(&row) {
        Some(PLIMPTON_322[row - 1])
    } else {
        None
    }
}

pub fn is_smooth_5(mut n: u64) -> bool {
    if n == 0 {
        return false;
    }
    for &factor in &[2, 3, 5] {
        while n % factor == 0 {
            n /= factor;
        }
    }
    n == 1
}

pub fn babylonian_sqrt_step(s: u64, x: u64) -> u64 {
    if x == 0 {
        return 0;
    }
    (x + s / x) / 2
}

pub fn inverse_entropy_damping(delta_h: f64) -> f64 {
    if delta_h <= 0.0 {
        1.0
    } else {
        (1.0 / (1.0 + delta_h)).min(1.0)
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn test_plimpton_triples() {
        for (i, &(s, l, d)) in PLIMPTON_322.iter().enumerate() {
            assert_eq!(
                s * s + l * l,
                d * d,
                "Row {} fails Pythagorean check",
                i + 1
            );
        }
    }

    #[test]
    fn test_regular_numbers() {
        assert!(is_smooth_5(60));
        assert!(is_smooth_5(12));
        assert!(is_smooth_5(30));
        assert!(!is_smooth_5(7));
        assert!(!is_smooth_5(11));
        assert!(!is_smooth_5(13));
    }
}
