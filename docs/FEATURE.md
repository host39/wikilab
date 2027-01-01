# wikilab Features

A public static guide helps beginners decide whether to run a homelab, start on existing hardware, compare tools and propose corrections. Anyone can read it on a phone or desktop. A contributor uses a GitHub account. The site owner controls publication and personal verdicts.

Supported describes behavior present in the reviewed revision. Required identifies approved work that remains. Open questions are outside those commitments.

## Feature Index

| ID | Area | Outcome | Status |
| --- | --- | --- | --- |
| [F-001](#f-001-decide-whether-to-start) | Getting Started | Decide Whether to Start | Supported |
| [F-002](#f-002-choose-a-first-machine) | Getting Started | Choose a First Machine | Supported |
| [F-003](#f-003-take-a-service-through-recovery) | Getting Started | Take a Service Through Recovery | Supported |
| [F-004](#f-004-navigate-without-a-site-account) | Getting Started | Navigate Without a Site Account | Supported |
| [F-005](#f-005-browse-by-purpose) | Tool Catalog | Browse by Purpose | Supported |
| [F-006](#f-006-inspect-a-tool) | Tool Catalog | Inspect a Tool | Supported |
| [F-007](#f-007-separate-measurement-from-opinion) | Tool Catalog | Separate Measurement From Opinion | Supported |
| [F-008](#f-008-compare-measured-performance) | Tool Catalog | Compare Measured Performance | Supported |
| [F-009](#f-009-request-a-topic) | Contributions | Request a Topic | Supported |
| [F-010](#f-010-correct-an-existing-page) | Contributions | Correct an Existing Page | Supported |
| [F-011](#f-011-validate-published-material) | Contributions | Validate Published Material | Supported |
| [F-012](#f-012-extend-the-hardware-guides) | Contributions | Extend the Hardware Guides | Required |
| [F-013](#f-013-review-and-publish-suggestions) | Contributions | Review and Publish Suggestions | Supported |

## Getting Started

### F-001 Decide Whether to Start

**Supported.** Explain what running services at home entails, useful personal goals and cases where maintenance outweighs the benefit. Direct newcomers from the landing page to the introduction, existing hardware and first steps. A reader can decline to run a lab without encountering a purchase or registration gate.

**Acceptance.** On a narrow phone, start from the front page and identify a reason to proceed, a reason to wait and an option that costs no new hardware.

### F-002 Choose a First Machine

**Supported.** Explain how to repurpose an existing machine including a spare laptop. Discuss storage, memory and energy relative to the intended service. Keep durable guidance separate from changing prices.

**Acceptance.** A reader with a modest computer can choose a light first workload without a dedicated graphics card or a new server.

### F-003 Take a Service Through Recovery

**Supported.** Guide a beginner through installing Linux, connecting with an SSH key, using a container runtime and starting a small music or calendar service. Explain recreating the container, checking persistent data and restoring a copy before adding private remote access. Avoid recommending public router ports. Point to automation when manual setup grows.

**Acceptance.** The reader can distinguish recreating a container from restoring data and locate the private networking guide without opening a public port.

### F-004 Navigate Without a Site Account

**Supported.** Serve static pages and locally hosted assets with phone and desktop navigation, search, light and dark presentation, page sections and links to source edits. Maintain links under the configured deployment prefix. External references require a deliberate navigation.

**Acceptance.** Load a nested page directly, follow an internal cross-reference, search for the same tool and return to the guide. Page rendering must not require third-party assets.

## Tool Catalog

### F-005 Browse by Purpose

**Supported.** List the owner's public apps separately from public infraflow tools. Group the latter by photos and media, files and documents, calendars and planning, home and money, development and data, access and security, and running the lab. Within a group sort titles in English. Show the description and a link. Listing alone implies no recommendation.

**Acceptance.** A newly included tool appears in its own group in alphabetical position. An empty configured group fails validation rather than yielding a misleading list.

### F-006 Inspect a Tool

**Supported.** Show the license, source, maker website when available, setup location for managed tools, supporting services and whether the example leaves it off. Explain in order what it does, strengths, limits, performance and the owner's verdict. Distinguish a first-party app from an independently maintained tool.

**Acceptance.** An optional service identifies its dependencies and does not imply it starts automatically. A missing website does not obscure its source.

### F-007 Separate Measurement From Opinion

**Supported.** Publish measurements only with a date, version, hardware, metric, value and public reproducible method. Show when evidence is missing. A baseline or an actual measurement permits a measured label. Only an owner-authored verdict with date, usage, summary, strengths and drawbacks earns the review label.

**Acceptance.** A measured app without a verdict is marked measured but remains unreviewed. Never fill a gap with a vendor estimate, generated endorsement or zero.

### F-008 Compare Measured Performance

**Supported.** Show the owner app baseline and what each measurement excludes. Distinguish startup, idle, peak and memory after load, CPU and request performance. Explain the sample workload of 32 connections for 30 seconds, four reads per write except read-only runs, and memory 20 seconds afterwards. One core is 100 percent. State that different workloads make simple rankings misleading.

**Acceptance.** A reader can tell whether a result includes writes and whether a missing measurement was excluded. CPU above 100 percent can represent multiple cores.

## Contributions

### F-009 Request a Topic

**Supported.** Offer a public issue form from the guide. Require subject, intended reader and desired outcome. Offer three audiences in both forms, prospective owners, first-time builders and existing operators. Links and experience are optional. Explain the public nature of the submission and warn against posting private information.

**Acceptance.** A reader can propose a page without editing source or obtaining publication rights. Submission leaves the live site unchanged.

### F-010 Correct an Existing Page

**Supported.** Offer a correction form requiring the page, problem and proposed text. Evidence and audience are optional. Also expose an edit link to propose changes directly. Owner review determines publication. Point back to the result or explain rejection.

**Acceptance.** A reader can report an unclear paragraph separately from requesting a new page. Opening a form alone does not submit a correction.

### F-011 Validate Published Material

**Supported.** Validate required tool sections and fact, measurement and verdict displays, structured content, internal links and the built site. Keep real host details, private tools and identifying information out of public pages.

**Acceptance.** A tool missing its limits section fails the content check. A broken internal destination fails the built-link check.

### F-012 Extend the Hardware Guides

**Required.** Build on the published guidance on reuse, GPU and AV1 suitability and operating cost calculations. Expand software choices, practical configurations, memory, spending, power optimization, graphics and AV1 support. Explain when a cheaper older machine suffices. Label actual owner experience distinctly from general advice.

**Acceptance.** Compare an older available machine and a newer one for a media workload. Identify the workload that benefits from newer hardware without depending on current prices.

### F-013 Review and Publish Suggestions

**Supported.** The owner reviews the submission, checks sources, publishes accepted changes and closes the issue with the outcome. Keep suggestions distinct from approved content.

**Acceptance.** A rejected proposal yields no publication. An accepted correction can be traced to reviewed text and the contributor can find the outcome.

## Open Questions

Which accepted topics get dedicated guides and how much of drafting should be automated remain open. A live price catalog and price maintenance are outside the current scope. An interactive calculator is deferred.
