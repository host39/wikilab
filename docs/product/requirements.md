# Requirements

## The product

Wikilab is a community-maintained getting-started guide to home labs. It should help a beginner decide whether a lab is worth running, what they can do with hardware they already own, and which topics to learn next. It should work on a phone browser as well as a desktop without requiring an account, a native app or ongoing maintenance of a live shopping catalog.

## First release

- Publish a readable introductory page that explains the guide's purpose, who home labbing can help and who may not need it. Include useful starting advice where it is stable enough to publish. Do not imply that readers must buy a server to begin.
- Explain how to request a new topic or propose a correction. A contributor can follow the link to a GitHub issue template, state the intended audience and describe the information or change they want. The first site does not need automated community triage or content generation.

### Additional project details

- Scaffold the existing blank repo and ship one introductory page explaining the purpose and future coverage, with reliable beginner information. Responsive front-end-only site, including phone-sized screens; no mobile app or backend. React was suggested as easiest; choose the most suitable front end.

## How the guide grows

- Cover beginner hardware, software options, simple configurations, RAM/compute considerations, when a GPU helps, what AV1 support changes, and power/cost tradeoffs. Explain why a cheaper older machine may be enough rather than positioning newer hardware as a universal recommendation.
- Over time, include the owner's actual setup and what worked or did not work, clearly distinguished from generally applicable advice. A calculator could later help compare tradeoffs; current prices and other fast-changing data are not an initial commitment.
- Treat community issues as proposed changes. An accepted issue should be able to become a new page or update an existing one, with owner review and AI help when useful.

### Additional project details

- Future guide: using an existing laptop versus buying hardware, software choices/alternatives and configurations, owner's eventual lab setup and recommendations, RAM and spending guidance, AV1 capability tradeoffs (e.g. newer Core Ultra 5 versus an older cheaper chip), GPU need, power optimization, and possibly an interactive price calculator. Do not add live RAM prices or ongoing pricing maintenance now.
- Add a visible invite to open GitHub issues and a template for requesting pages or proposing changes. Future workflow: owner/community explains content in an issue, AI flags/summarizes contributions for review and adds or updates pages. Do not build that automation in the first scaffold.

## What to validate

A beginner on a phone can learn what a lab is for, identify an option that uses existing hardware, and find the next step. A contributor can submit a well-scoped improvement without needing access to publish the website.
