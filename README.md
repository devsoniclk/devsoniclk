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

Selected contributions accepted by upstream maintainers.

| Organisation | Project | Focus |
| :--- | :--- | :--- |
| **Google DeepMind** | [formal-conjectures](https://github.com/google-deepmind/formal-conjectures), [gbench](https://github.com/google-deepmind/gbench), [physics-IQ-benchmark](https://github.com/google-deepmind/physics-IQ-benchmark) | Formal mathematics documentation, performance benchmarking and research tooling |
| **WSO2** | [fhir-server](https://github.com/wso2/fhir-server), [integration-store](https://github.com/wso2/integration-store) | FHIR validation, search indexing and integration documentation |
| **Google** | [go-github](https://github.com/google/go-github) | GitHub API client reliability and ruleset support |
| **Salesforce** | [design-system-react](https://github.com/salesforce/design-system-react) | Accessible design system components |
| **Adobe** | [jsonschema2md](https://github.com/adobe/jsonschema2md) | JSON Schema documentation reliability |
| **GovTech Singapore** | [sgds-web-component](https://github.com/GovTechSG/sgds-web-component) | Design system component reliability |
| **JetBrains** | [markdown](https://github.com/JetBrains/markdown) | Markdown parsing and HTML rendering |
| **Red Hat** | [yaml-language-server](https://github.com/redhat-developer/yaml-language-server) | Language server capability handling |
| **Ansible** | [ansible](https://github.com/ansible/ansible) | Platform detection and filter documentation |
| **Roche** | [pyreadstat](https://github.com/Roche/pyreadstat) | Data format export test coverage |
| **Bosch** | [rbbuild](https://github.com/boschglobal/rbbuild) | Package name parsing and round-trip correctness |

<details>
<summary><strong>Explore all merged contributions</strong></summary>

**[google-deepmind/formal-conjectures](https://github.com/google-deepmind/formal-conjectures)**

- [#11173](https://github.com/google-deepmind/formal-conjectures/pull/11173) · docs(Wikipedia/SerreMultiplicityConjectures): record the claimed positivity result
- [#11172](https://github.com/google-deepmind/formal-conjectures/pull/11172) · docs(Paper/EisenbudGreenHarris): record the claimed characteristic-zero case
- [#10953](https://github.com/google-deepmind/formal-conjectures/pull/10953) · feat(ForMathlib): add primitive sets in a commutative monoid
- [#10957](https://github.com/google-deepmind/formal-conjectures/pull/10957) · feat(ForMathlib): move OrdinalGraphRamsey into the ordinal partition relations
- [#10904](https://github.com/google-deepmind/formal-conjectures/pull/10904) · feat(ErdosProblems/367): record that abc implies part (i)
- [#10671](https://github.com/google-deepmind/formal-conjectures/pull/10671) · feat(ErdosProblems/935): record that abc implies parts (i) and (iii)
- [#10669](https://github.com/google-deepmind/formal-conjectures/pull/10669) · feat(Wikipedia/NonInnerAutomorphism): link the Palomar proofs of Gaschütz's theorem and its corollary
- [#10130](https://github.com/google-deepmind/formal-conjectures/pull/10130) · fix(PrimeDivisors): numPrimeDivisors counts the distinct primes of |G|
- [#10464](https://github.com/google-deepmind/formal-conjectures/pull/10464) · feat(Wikipedia/TwinPrimes): add Chen's theorem and the 246 bounded-gap theorem as solved variants
- [#10471](https://github.com/google-deepmind/formal-conjectures/pull/10471) · feat(Wikipedia/PrimesAndPerfectSquares): add Iwaniec's almost-prime result as a solved variant
- [#10129](https://github.com/google-deepmind/formal-conjectures/pull/10129) · fix(Constants): drop the stray minus sign in gompertzConstant

**[google-deepmind/gbench](https://github.com/google-deepmind/gbench)**

- [#98](https://github.com/google-deepmind/gbench/pull/98) · fix(perf): read SSE the same way on both measurement paths
- [#54](https://github.com/google-deepmind/gbench/pull/54) · Budget an image with the served model's own per-image soft tokens

**[google-deepmind/physics-IQ-benchmark](https://github.com/google-deepmind/physics-IQ-benchmark)**

- [#104](https://github.com/google-deepmind/physics-IQ-benchmark/pull/104) · Only sync the FPS variants the bucket holds in the download script

**[wso2/fhir-server](https://github.com/wso2/fhir-server)**

- [#159](https://github.com/wso2/fhir-server/pull/159) · fix(index): honour [n] selectors and index inline resources as references
- [#158](https://github.com/wso2/fhir-server/pull/158) · fix(fhirpath): expand ofType() choice paths in EvaluateBool
- [#153](https://github.com/wso2/fhir-server/pull/153) · fix(handler): match _summary codes case-insensitively
- [#146](https://github.com/wso2/fhir-server/pull/146) · fix(handler): match Content-Type case-insensitively

**[wso2/integration-store](https://github.com/wso2/integration-store)**

- [#110](https://github.com/wso2/integration-store/pull/110) · fix: keep Ballerina mentions in coordinated phrases

**[google/go-github](https://github.com/google/go-github)**

- [#4808](https://github.com/google/go-github/pull/4808) · fix: Accept an HTTP-date in Retry-After
- [#4800](https://github.com/google/go-github/pull/4800) · fix: Model the missing ruleset and branch rule types

**[salesforce/design-system-react](https://github.com/salesforce/design-system-react)**

- [#3397](https://github.com/salesforce/design-system-react/pull/3397) · fix(slider): keep a caller aria-describedby alongside the error message

**[adobe/jsonschema2md](https://github.com/adobe/jsonschema2md)**

- [#849](https://github.com/adobe/jsonschema2md/pull/849) · fix: render enum values that are objects instead of throwing

**[GovTechSG/sgds-web-component](https://github.com/GovTechSG/sgds-web-component)**

- [#1005](https://github.com/GovTechSG/sgds-web-component/pull/1005) · fix(Tooltip): ignore a stale bubble ref after computePosition resolves
- [#1008](https://github.com/GovTechSG/sgds-web-component/pull/1008) · fix(Select): keep focus on the control clicked when the menu closes
- [#1009](https://github.com/GovTechSG/sgds-web-component/pull/1009) · fix(AccordionItem): give the header button the id its region refers to

**[JetBrains/markdown](https://github.com/JetBrains/markdown)**

- [#281](https://github.com/JetBrains/markdown/pull/281) · fix: drop a paragraph continuation line's indentation from the HTML
- [#282](https://github.com/JetBrains/markdown/pull/282) · fix: decode a named reference that expands to more than one code point

**[redhat-developer/yaml-language-server](https://github.com/redhat-developer/yaml-language-server)**

- [#1414](https://github.com/redhat-developer/yaml-language-server/pull/1414) · Guard the folding range capability read

**[ansible/ansible](https://github.com/ansible/ansible)**

- [#88087](https://github.com/ansible/ansible/pull/88087) · Correct the documented names of three filter plugins and the md5 example
- [#88077](https://github.com/ansible/ansible/pull/88077) · pkg_mgr - detect installp on AIX at /usr/sbin/installp

**[Roche/pyreadstat](https://github.com/Roche/pyreadstat)**

- [#366](https://github.com/Roche/pyreadstat/pull/366) · Only align the dtypes in the xport multiprocess test when they differ

**[boschglobal/rbbuild](https://github.com/boschglobal/rbbuild)**

- [#24](https://github.com/boschglobal/rbbuild/pull/24) · Fix the round-trip of a dashed package name without a version

**[akshaysharma1088/dataranger](https://github.com/akshaysharma1088/dataranger)**

- [#255](https://github.com/akshaysharma1088/dataranger/pull/255) · feat(patrol): read from a SQLite file with --sqlite
- [#247](https://github.com/akshaysharma1088/dataranger/pull/247) · fix(patrol): read a whole-number segment as one label on both sides
- [#245](https://github.com/akshaysharma1088/dataranger/pull/245) · fix(patrol): compare a segment as text on both sides
- [#236](https://github.com/akshaysharma1088/dataranger/pull/236) · fix(totals): compare a trailer only against the rows it covers
- [#227](https://github.com/akshaysharma1088/dataranger/pull/227) · feat(patrol): read .xlsx workbooks with the excel extra
- [#228](https://github.com/akshaysharma1088/dataranger/pull/228) · feat(cli): shell completion for bash and zsh
- [#217](https://github.com/akshaysharma1088/dataranger/pull/217) · feat(patrol): read from Postgres with --postgres
- [#159](https://github.com/akshaysharma1088/dataranger/pull/159) · examples: add GitLab CI scheduled patrol (closes #103)

**[alecthomas/chroma](https://github.com/alecthomas/chroma)**

- [#1718](https://github.com/alecthomas/chroma/pull/1718) · fix(lexers/html): treat a less-than that does not open a tag as text
- [#1717](https://github.com/alecthomas/chroma/pull/1717) · fix(lexers/css): allow escapes in identifiers
- [#1716](https://github.com/alecthomas/chroma/pull/1716) · fix(lexers/sql): lex dollar-quoted strings and positional parameters

**[ashlrai/phantom-secrets](https://github.com/ashlrai/phantom-secrets)**

- [#1682](https://github.com/ashlrai/phantom-secrets/pull/1682) · docs: update SUPPORT.md release snapshot to v0.8.11

**[BaaRai/ARTEX](https://github.com/BaaRai/ARTEX)**

- [#1807](https://github.com/BaaRai/ARTEX/pull/1807) · fix(server): measure the goal length floor in characters, not bytes

**[CodeWithCJ/SparkyFitness](https://github.com/CodeWithCJ/SparkyFitness)**

- [#4354](https://github.com/CodeWithCJ/SparkyFitness/pull/4354) · fix(server): compare serving units in standard spelling when a food snapshot changes

**[cognicore-dev/cognicore-env](https://github.com/cognicore-dev/cognicore-env)**

- [#273](https://github.com/cognicore-dev/cognicore-env/pull/273) · tests: cover AsyncMemoryBackend (cognicore/memory/async_wrapper.py)

**[csa7mdm/a2a-gateway](https://github.com/csa7mdm/a2a-gateway)**

- [#23](https://github.com/csa7mdm/a2a-gateway/pull/23) · fix(security): bound the per-tenant rate-limiter bucket map
- [#14](https://github.com/csa7mdm/a2a-gateway/pull/14) · test: cover JSON media types with charset parameters in the content-type check

**[DarkWorldCoder/market-mirror](https://github.com/DarkWorldCoder/market-mirror)**

- [#1023](https://github.com/DarkWorldCoder/market-mirror/pull/1023) · Name the variable when a numeric setting does not parse

**[goreleaser/goreleaser](https://github.com/goreleaser/goreleaser)**

- [#7434](https://github.com/goreleaser/goreleaser/pull/7434) · fix(brew,cask): keep caveats out of Ruby interpolation

**[h3js/srvx](https://github.com/h3js/srvx)**

- [#403](https://github.com/h3js/srvx/pull/403) · fix(node): give a converted node handler the request signal

**[jtalk22/slack-mcp-server](https://github.com/jtalk22/slack-mcp-server)**

- [#379](https://github.com/jtalk22/slack-mcp-server/pull/379) · fix(storage): create the temp file 0600 so a token is never world-readable
- [#366](https://github.com/jtalk22/slack-mcp-server/pull/366) · fix(export): mark a slack_get_full_conversation export truncated at max_messages
- [#356](https://github.com/jtalk22/slack-mcp-server/pull/356) · test: cover incomplete flag in slack_get_full_conversation

**[leandro-jm/mcp-gateway](https://github.com/leandro-jm/mcp-gateway)**

- [#37](https://github.com/leandro-jm/mcp-gateway/pull/37) · feat(redaction): add cuit detector for Argentine CUIT and CUIL

**[LGDiMaggio/predictive-maintenance-mcp](https://github.com/LGDiMaggio/predictive-maintenance-mcp)**

- [#171](https://github.com/LGDiMaggio/predictive-maintenance-mcp/pull/171) · ci: run flake8 over tests and benchmarks and clear existing findings

**[mbailey/voicemode](https://github.com/mbailey/voicemode)**

- [#630](https://github.com/mbailey/voicemode/pull/630) · fix(conch): do not clear an active lock whose flock is still held

**[NPC-Worldwide/npcpy](https://github.com/NPC-Worldwide/npcpy)**

- [#453](https://github.com/NPC-Worldwide/npcpy/pull/453) · fix(gen): refuse a base model named by an untrusted adapter config

**[pierridotite/reponebula](https://github.com/pierridotite/reponebula)**

- [#16](https://github.com/pierridotite/reponebula/pull/16) · Add a security tools theme

**[pinto-notes/pinto-notes](https://github.com/pinto-notes/pinto-notes)**

- [#775](https://github.com/pinto-notes/pinto-notes/pull/775) · Add tests for stripMarkup, parseType, typeSpec and tableCells

**[pygments/pygments](https://github.com/pygments/pygments)**

- [#3650](https://github.com/pygments/pygments/pull/3650) · CSS: allow escapes in identifiers
- [#3651](https://github.com/pygments/pygments/pull/3651) · HTML: lex a bare '&lt;' as text, not an error

**[Samyrrrrrr990/openleads](https://github.com/Samyrrrrrr990/openleads)**

- [#46](https://github.com/Samyrrrrrr990/openleads/pull/46) · signals digest: add signals_digest_every (daily or weekly)

**[wmentor/go-magnetar](https://github.com/wmentor/go-magnetar)**

- [#646](https://github.com/wmentor/go-magnetar/pull/646) · fix(chatcmd): return /exec usage and block messages through ChatCommandResponse.Stdout

</details>

<div align="center">

<br>

*⭐ Star any repository you find useful to bookmark it | Follow [@devsoniclk](https://github.com/devsoniclk) for production tools & infrastructure releases.*

<br>

<img src="assets/stack.svg" alt="tech stack" width="100%">

</div>
