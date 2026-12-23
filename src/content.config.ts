import { docsLoader } from "@astrojs/starlight/loaders";
import { docsSchema } from "@astrojs/starlight/schema";
import { defineCollection } from "astro:content";
import { z } from "astro/zod";

/** One number somebody measured. Never an estimate, and never a maker's claim. */
const measurement = z.object({
  date: z.coerce.date(),
  version: z.string(),
  hardware: z.string(),
  what: z.string(),
  value: z.string(),
  /** Where the method and the raw numbers are, so anyone can repeat it. */
  method: z.url(),
});

/** What the owner of the lab thinks after using the tool. Only the owner writes it. */
const verdict = z.object({
  date: z.coerce.date(),
  usedFor: z.string(),
  summary: z.string(),
  pros: z.array(z.string()).min(1),
  cons: z.array(z.string()).min(1),
});

const tool = z.object({
  license: z.string(),
  /** The makers' website. Left out when the source code is all there is. */
  website: z.url().optional(),
  source: z.url(),
  /** Folder or file in host39/infraflow that sets the tool up. Left out for the owner's own apps, which are not in it. */
  infraflow: z.string().optional(),
  /** Off in infraflow's example until somebody switches it on. */
  offByDefault: z.boolean().default(false),
  /** Other services infraflow starts for it. */
  runsWith: z.array(z.string()).default([]),
  /** Name in src/data/performance.json, for an app that is part of the performance baseline. */
  baseline: z.string().optional(),
  /** What the baseline does not cover for this app. */
  notMeasured: z.array(z.string()).default([]),
  measurements: z.array(measurement).default([]),
  verdict: verdict.optional(),
});

export type Tool = z.infer<typeof tool>;

export const collections = {
  docs: defineCollection({
    loader: docsLoader(),
    schema: docsSchema({ extend: z.object({ tool: tool.optional() }) }),
  }),
};
