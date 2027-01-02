# WikiLab Architecture

## Build and hosting

Astro Starlight builds Markdown content and component views to static assets for GitHub Pages. The pages, bundled fonts, dark mode and navigation are served from the same host. Build the browseable search index with the site and query in the browser. No backend, database or site sign-in is required.

## Content model

Group introductory pages by the reader's stage and catalog entries by intent. Use typed front matter for tool identity, facts, capabilities, limitations and verdict presentation. Measurement records include the hardware, workload and context needed to interpret a result. Render facts, observations and opinion distinctly. The same content adapts to phone and desktop and remains navigable with keyboard controls.

## Editorial workflow

A reader follows an issue form to suggest a topic or correct an existing page. The maintainer reviews evidence, publishes a source edit when accepted and records the disposition. Validate content schemas, component inputs, builds and published link targets before delivery. Keep optional interactive components local to the page and avoid introducing a service dependency.
