import starlight from "@astrojs/starlight";
import { defineConfig } from "astro/config";

const site = "https://host39.github.io";
const base = "/wikilab";

export default defineConfig({
  site,
  base,
  // Every page is a folder, so relative links such as ../immich/ work under any base.
  trailingSlash: "always",
  integrations: [
    starlight({
      title: "wikilab",
      description:
        "A getting-started guide to homelabs and notes on the self-hosted tools that run in one.",
      logo: {
        light: "./docs/brand/logo/svg/wikilab-lockup.svg",
        dark: "./docs/brand/logo/svg/wikilab-lockup-white.svg",
        replacesTitle: true,
      },
      favicon: "/favicon.svg",
      customCss: [
        "@fontsource-variable/inter",
        "@fontsource-variable/outfit",
        "@fontsource-variable/jetbrains-mono",
        "./src/styles/theme.css",
      ],
      social: [{ icon: "github", label: "GitHub", href: "https://github.com/host39/wikilab" }],
      editLink: { baseUrl: "https://github.com/host39/wikilab/edit/main/" },
      lastUpdated: true,
      head: [
        {
          tag: "meta",
          attrs: { property: "og:image", content: `${site}${base}/social.png` },
        },
        {
          tag: "link",
          attrs: { rel: "apple-touch-icon", href: `${base}/apple-touch-icon.png` },
        },
      ],
      sidebar: [
        {
          label: "Start Here",
          items: ["start/introduction", "start/hardware-you-own", "start/first-steps"],
        },
        {
          label: "Tools",
          items: [
            { slug: "tools", label: "All Tools" },
            ...[
              ["The Owner's Own Apps", "apps"],
              ["Photos and Media", "media"],
              ["Files and Documents", "files"],
              ["Calendars, Notes and Planning", "planning"],
              ["Home, Health and Money", "life"],
              ["Development and Data", "data"],
              ["Access and Security", "access"],
              ["Running the Lab", "platform"],
            ].map(([label, folder]) => ({
              label,
              collapsed: true,
              items: [{ autogenerate: { directory: `tools/${folder}` } }],
            })),
          ],
        },
        { label: "About", items: ["about/how-pages-are-written", "about/performance-baseline", "about/contribute"] },
      ],
    }),
  ],
});
