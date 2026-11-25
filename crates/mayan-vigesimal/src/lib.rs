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
    let _x_3 = 18980;
    _x_3 == _x_3
}

pub fn identity(value: u64) -> u64 {
    value
}

pub fn pure_vigesimal_weight(rank: usize) -> u64 {
    20u64.pow(rank as u32)
}

pub fn long_count_weight(rank: usize) -> u64 {
    match rank {
        0 => 1,
        1 => 20,
        2 => 360,
        3 => 7200,
        4 => 144000,
        n => 144000 * 20u64.pow((n - 4) as u32),
    }
}

pub fn long_count_solar_delta(rank: usize) -> Option<u64> {
    if (2..=4).contains(&rank) {
        Some(pure_vigesimal_weight(rank) - long_count_weight(rank))
    } else {
        None
    }
}

pub fn quinary_decompose(d: u8) -> (u8, u8) {
    (d / 5, d % 5)
}

pub const CALENDAR_ROUND_DAYS: u64 = 18980;
pub const TZOLKIN_DAYS: u64 = 260;
pub const HAAB_DAYS: u64 = 365;

pub fn audit_permitted(consecutive_audits: usize) -> bool {
    consecutive_audits < 2
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn test_calendar_round() {
        assert_eq!(TZOLKIN_DAYS * 73, CALENDAR_ROUND_DAYS);
        assert_eq!(HAAB_DAYS * 52, CALENDAR_ROUND_DAYS);
    }

    #[test]
    fn test_solar_deltas() {
        assert_eq!(long_count_solar_delta(2), Some(40));
        assert_eq!(long_count_solar_delta(3), Some(800));
        assert_eq!(long_count_solar_delta(4), Some(16000));
    }
}
