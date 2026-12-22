<div align="center">

<img src="assets/hero.svg" alt="devsoniclk" width="100%">

<br><br>

[![Follow on GitHub](https://img.shields.io/github/followers/devsoniclk?label=Follow%20%40devsoniclk&style=for-the-badge&color=d97706&logo=github)](https://github.com/devsoniclk)
[![X Follow](https://img.shields.io/badge/X%20%2F%20Twitter-%40BeingDananjaye-1e293b?style=for-the-badge&logo=x)](https://x.com/BeingDananjaye)
[![Consulting](https://img.shields.io/badge/Ventures-dlxconsult.com-0f172a?style=for-the-badge&logo=safari)](https://dlxconsult.com)

<br>

<img src="assets/gomu-stats.svg" alt="profile numbers" width="100%">

<br>

<img src="assets/telemetry.svg" alt="contributions by month" width="100%">

<br>

<img src="assets/status.svg" alt="at a glance" width="100%">

<br>

<img src="assets/manifest.svg" alt="what I maintain" width="100%">

</div>

### What I build

Security and reliability tooling for AI agents, mostly Python.

- **[agent-witness](https://github.com/devsoniclk/agent-witness)**: Merkle action trees and `.witness` audit receipts for agent actions.
- **[solana-tx-lens](https://github.com/devsoniclk/solana-tx-lens)**: Simulates a Solana transaction, prints the CPI tree, decodes Anchor errors. CLI: `sol-lens`.
- **[rollback](https://github.com/devsoniclk/rollback)**: Checkpoints and reverts the filesystem writes an agent makes, with diff and replay.
- **[mcp-shield](https://github.com/devsoniclk/mcp-shield)**: Scans MCP servers for prompt injection and secret exfiltration.
- **[tripwire](https://github.com/devsoniclk/tripwire)**: Stops a runaway agent loop before it burns the token budget.
- **[crucible](https://github.com/devsoniclk/crucible)**: Turns production agent failures into regression tests. CLI: `postmortem`.
- **[mcp-guard](https://github.com/devsoniclk/mcp-guard)**: Policy firewall between an agent and an MCP server: allow/deny, secret redaction, injection detection, audit log. No dependencies.
- **[cerberus](https://github.com/devsoniclk/cerberus)**: x402 payment firewall: blocks unauthorised spends before signing.
- **[crashpad](https://github.com/devsoniclk/crashpad)**: Simulate-before-execute checks for DeFi transactions: slippage and MEV exposure.
- **[hydra](https://github.com/devsoniclk/hydra)**: x402 facilitator with multi-facilitator failover.

### Merged upstream

Changes I landed in other people's projects, merged by their maintainers.

**Google DeepMind**

- [formal-conjectures#10957](https://github.com/google-deepmind/formal-conjectures/pull/10957) - feat(ForMathlib): move OrdinalGraphRamsey into the ordinal partition relations - 2026-12-21
- [formal-conjectures#10904](https://github.com/google-deepmind/formal-conjectures/pull/10904) - feat(ErdosProblems/367): record that abc implies part (i) - 2026-12-21
- [formal-conjectures#10671](https://github.com/google-deepmind/formal-conjectures/pull/10671) - feat(ErdosProblems/935): record that abc implies parts (i) and (iii) - 2026-12-17
- [formal-conjectures#10669](https://github.com/google-deepmind/formal-conjectures/pull/10669) - feat(Wikipedia/NonInnerAutomorphism): link the Palomar proofs of Gaschütz's theorem and its corollary - 2026-12-16
- [formal-conjectures#10130](https://github.com/google-deepmind/formal-conjectures/pull/10130) - fix(PrimeDivisors): numPrimeDivisors counts the distinct primes of |G| - 2026-12-16
- [formal-conjectures#10464](https://github.com/google-deepmind/formal-conjectures/pull/10464) - feat(Wikipedia/TwinPrimes): add Chen's theorem and the 246 bounded-gap theorem as solved variants - 2026-12-14
- [formal-conjectures#10471](https://github.com/google-deepmind/formal-conjectures/pull/10471) - feat(Wikipedia/PrimesAndPerfectSquares): add Iwaniec's almost-prime result as a solved variant - 2026-12-14
- [formal-conjectures#10129](https://github.com/google-deepmind/formal-conjectures/pull/10129) - fix(Constants): drop the stray minus sign in gompertzConstant - 2026-12-13
- [gbench#98](https://github.com/google-deepmind/gbench/pull/98) - fix(perf): read SSE the same way on both measurement paths - 2026-12-22
- [gbench#54](https://github.com/google-deepmind/gbench/pull/54) - Budget an image with the served model's own per-image soft tokens - 2026-12-15
- [physics-IQ-benchmark#104](https://github.com/google-deepmind/physics-IQ-benchmark/pull/104) - Only sync the FPS variants the bucket holds in the download script - 2026-12-15

**WSO2**

- [fhir-server#153](https://github.com/wso2/fhir-server/pull/153) - fix(handler): match _summary codes case-insensitively - 2026-12-17
- [fhir-server#146](https://github.com/wso2/fhir-server/pull/146) - fix(handler): match Content-Type case-insensitively - 2026-12-11
- [integration-store#110](https://github.com/wso2/integration-store/pull/110) - fix: keep Ballerina mentions in coordinated phrases - 2026-12-22

**Google**

- [go-github#4808](https://github.com/google/go-github/pull/4808) - fix: Accept an HTTP-date in Retry-After - 2026-12-20
- [go-github#4800](https://github.com/google/go-github/pull/4800) - fix: Model the missing ruleset and branch rule types - 2026-12-19

**Ansible**

- [ansible#88087](https://github.com/ansible/ansible/pull/88087) - Correct the documented names of three filter plugins and the md5 example - 2026-12-21
- [ansible#88077](https://github.com/ansible/ansible/pull/88077) - pkg_mgr - detect installp on AIX at /usr/sbin/installp - 2026-12-17

**Roche**

- [pyreadstat#366](https://github.com/Roche/pyreadstat/pull/366) - Only align the dtypes in the xport multiprocess test when they differ - 2026-12-21

**Bosch**

- [rbbuild#24](https://github.com/boschglobal/rbbuild/pull/24) - Fix the round-trip of a dashed package name without a version - 2026-12-21

<div align="center">

<br>

*⭐ Star any repository you find useful to bookmark it | Follow [@devsoniclk](https://github.com/devsoniclk) for production tools & infrastructure releases.*

<br>

<img src="assets/stack.svg" alt="tech stack" width="100%">

</div>
