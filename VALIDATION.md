# Website review · 12 December 2026

Scope covers the root static site at commit 231dbcd plus the redesign on redesign/field-notes. The existing GitHub Pages workflow, custom domain, robots policy, verification file, CV and separate project sites are unchanged. No remote deployment was performed.

## Measurements

Local Lighthouse 12.8.2, simulated mobile, headless Chrome 158, Python HTTP server, homepage. These are lab measurements and will vary on another machine and host.

| Check | Final run | Target |
| --- | ---: | ---: |
| Performance | 99 | >95 |
| Accessibility | 100 | >95 |
| SEO | 100 | >95 |
| Best practices | 100 | — |
| Largest contentful paint | 2.178 s | <2.5 s |
| Cumulative layout shift | 0 | <0.1 |
| Total blocking time | 0 ms | — |

The first run scored 87 with 510 ms of blocking time. Precomputing the terrain as responsive WebP removed canvas drawing from startup. There is no continuous rendering loop. The maximum observed Event Timing duration in a scripted keyboard run was 48 ms. Field INP remains unmeasured. Real traffic over time is required to assess field targets. The local server lacks production caching and compression. Lighthouse still identified image sizing and render-blocking CSS as optimization opportunities.

## QA record

- Inspected Chrome layouts at 1920, 1440, 1024, 768 and 390 CSS pixels. Checked 320 for overflow as well. Revised hero spacing, name tracking, intro length, mesh edges and tablet clearances. Full-page screenshots use reduced motion and force the lazy portrait to load. Motion replay controls are hidden under reduced motion.
- axe-core 4.14.1 found zero violations on the homepage at 1440 and 390 with one case study expanded, and on all five articles at 390 after making overflowing code and tables keyboard focusable. This is an automated sample. WCAG 2.2 AA conformance still needs manual assistive technology review.
- Tested focus and Enter on all terrain links, destination fragments, all disclosure controls, replay controls, the retrieval route change, CV download and a script-disabled mobile visit. No browser errors observed. No real-device, Safari or Firefox pass.
- Ran node --check on both JavaScript sources, git diff --check and an isolated reconstruction of the Pages artifact. Checked 91 local URL references including fragment targets, JSON-LD parsing, canonical values, page titles, unique IDs, single H1s and XML parsing. Existing five article paths remain stable. Added the missing Patterns article and the MCP project to sitemap.xml. Existing RSS GUIDs retained. Search positions and search-engine recrawling cannot be verified locally.
- Of 38 distinct HTTPS targets (including sitemap routes), 35 returned 200 across two passes. Some GitHub requests timed out individually. LinkedIn returned 999 and npm web pages returned 403. The LinkedIn URL matches the CV and live profile. Both npm registry queries returned 200, including the version in the older article. No remote URL returned 404. This checks reachability, not third-party account visibility or delivery of email.
- In a temporary copy, regenerated every article and confirmed deterministic repeated builds. Created a draft and then published it locally. Verified escaping, highlighted Python, MathML, footnotes, table, project association and automatic feed, index and sitemap entries. No synthetic content entered the site.
- The public CV contains contact details as it did before. The existing site already links to this PDF. The redesign adds no phone number to HTML. Verify ongoing role, CV currency and contact preference before publication.

## Evidence and editorial choices

- [Personal site](https://www.navidmirnouri.com/), the supplied [CV](https://www.navidmirnouri.com/Navid_Mirnouri.pdf), and the five existing articles supply location, professional history, architecture and personal interests. TUM graduate study is coursework. The speech case is limited to public architecture, with no employer code or private data. The Odoo migration is completed per the CV. The speech project's deployment status is unspecified.
- [GitHub profile](https://github.com/navid72m), [project website](https://www.navidmirnouri.com/mcp-behave/) and [mcp-behave repository](https://github.com/navid72m/mcp-behave) document ongoing releases, monitoring, limitations and the experimental 0.8.0 eBPF backend. The demo linked by the project site is a GIF. The trace is schematic. No separate video was verified.
- [AdaptiveRAG](https://github.com/navid72m/adaptiveRAG) documents local embeddings, optional reranking and the strategy API. The two illustrated query paths are examples. [vecdbc](https://github.com/navid72m/vectorDatabase) documents the M2 Pro parallel insert timings in the Lab. These are published repository numbers, not independently rerun benchmarks. Both repositories are public and unarchived. Their future maintenance cadence is unknown.
- [Gemma model card](https://huggingface.co/navid72m/gemma-ai-books) documents LoRA, GGUF, llama.cpp and the two quantization variants. The precision strip is schematic. There is no claim of measured inference speed, memory use or training on Apple Silicon. The Apple Silicon benchmark concerns vector indexing. No unsupported hybrid retrieval, user counts, academic publications or archived project claims were added.
- Article bodies preserve the historical author's claims and dates. Those experiments were not repeated for this redesign. Old third-party analytics and article-like controls are absent from the new templates. No remote statistics API is used.

## Design review

| Reader | Review outcome |
| --- | --- |
| Technical hiring lead | The role and real system examples appear immediately. The first case distinguishes evidence, attribution and enforcement. |
| Recruiter | About leads to the portrait, downloadable PDF, dated roles and education. Contact is reachable from the header. |
| Researcher | Lab observations have sources and boundaries. Questions about intelligence appear as personal reading and writing. |
| Maintainer | Source, release notes, demo, study and packages are linked. Live popularity metrics add no dependency. |
| Collaborator | Each terrain label links to relevant work. Email and professional profiles close the page. |
| Designer | A bespoke monogram and blue relief map carry the identity. The paper notebook and portrait provide deliberate shifts in pace. |
| Architect | Expandable cases expose the difficult decisions around concurrent events, interrupted speech and retrieval cost. Performance claims stay scoped to the measured workloads. |

See SITE-GUIDE.md for preview, editing and deployment steps. Shipping requires separate approval.
