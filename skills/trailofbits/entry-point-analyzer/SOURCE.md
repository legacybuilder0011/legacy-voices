# Source

**Skill:** `entry-point-analyzer`

**Description:** Analyzes smart contract codebases to identify state-changing entry points for security auditing. Detects externally callable functions that modify state, categorizes them by access level (public, admin, role-restricted, contract-only), and generates structured audit reports. Excludes view/pure/read-only functions. Use when auditing smart contracts (Solidity, Vyper, Solana/Rust, Move, TON, CosmWasm) or when asked to find entry points, audit flows, external functions, access control patterns, or privileged operations.

**Collection:** Trail of Bits Security Skills

**Upstream repository:** https://github.com/trailofbits/skills

**Upstream path:** `plugins/entry-point-analyzer/skills/entry-point-analyzer`

This skill was imported from its upstream source. Refer to the upstream
repository's LICENSE for the terms under which this skill may be used,
modified, and redistributed. The original LICENSE file (if present in
the upstream) has been included alongside this SOURCE.md.
