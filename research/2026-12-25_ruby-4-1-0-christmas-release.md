# Research Notes: Ruby 4.1.0 Released (2026-12-25)

## Metadata
- **Slug:** `2026-12-25_ruby-4-1-0-christmas-release`
- **Category / Domain:** Software Development
- **Primary Audience:** `Intermediate`
- **Discovery Date:** 2026-12-25
- **Original Publication Date:** 2026-12-25
- **Event Date:** 2026-12-25
- **Credibility Status:** `Confirmed`

## Primary Sources
1. Official Ruby Release Announcement (HTTP 200 verified): `https://www.ruby-lang.org/en/news/2026/12/25/ruby-4-1-0-released/`
2. Phoronix coverage: `https://www.phoronix.com/`

## Verified Facts
- Ruby 4.1.0 was released on December 25, 2026 (posted by `naruse`), continuing Ruby's annual Christmas Day release tradition.
- **ZJIT Production-Ready:** Introduced in Ruby 4.0 as the next-gen successor to YJIT, ZJIT is now marked production-ready (`--zjit`). On `rubybench` (as of Dec 22, 2026), ZJIT outperforms YJIT on 30 of 49 non-microbenchmarks, while averaging ~3% slower on the 16 closest to real applications. It now inlines small methods and passed blocks.
- **Memory Usage:** On `railsbench`, Ruby 4.1 uses **96 MB** — **16% less** than Ruby 4.0 and the lowest since Ruby 3.2. Driven by compact instruction sequences, expanding GC slot sizes from 5 to 12, and shrinking small hashes from 160 bytes to as little as 64 bytes.
- **Per-Ractor Local GC:** The default GC now runs per Ractor (`Feature #22227`), collecting each Ractor's heap on its own thread without global stop-the-world pauses. In the official 16-worker JSON parsing benchmark (x86_64 Linux, 16 logical CPUs, `json 3.3.2`), Ruby 4.1 Ractors completed in **0.96s** vs **8.27s** in Ruby 4.0 (**8.6× faster**), outperforming forked processes at 8 or more workers.
- **Post-Quantum Cryptography (PQC):** Ruby 4.1 extends NIST PQC support (ML-KEM, ML-DSA, SLH-DSA via OpenSSL 3.5+) across standard libraries including OpenSSL (`encapsulate`/`decapsulate`), RubyGems (ML-DSA-65 default signing in `gem cert --build` with RSA fallback), Bundler, and dRuby (`drbssl`).
- **Windows:** Brings YJIT and official binaries to Windows.

## Analysis (Why It Matters)
- For years, Ruby developers faced two persistent critiques in production: memory footprint in Rails containers and weak multi-core parallelism without forking processes.
- A 16% drop in Rails RAM alongside an 8.6× Ractor speedup directly translates to lower server costs and viable in-process concurrency, while production-ready ZJIT signals the runtime's long-term compiler direction.
