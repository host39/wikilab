import type { Tool } from "@/content.config";

/** The `tool` block of the page being rendered. A page that uses a tool component must have one. */
export function currentTool(locals: App.Locals): Tool {
  const { entry, id } = locals.starlightRoute;
  if (!entry.data.tool) throw new Error(`${id} has no "tool" block in its front matter`);
  return entry.data.tool;
}

export const formatDate = (date: Date) =>
  date.toLocaleDateString("en-GB", { dateStyle: "long", timeZone: "UTC" });
