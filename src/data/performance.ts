import data from "@/data/performance.json";

/** Server numbers. Memory in MB, times in milliseconds, 100% CPU is one full core. */
export interface ServerResult {
  idleMb: number;
  peakMb: number;
  afterMb: number;
  idleCpuPercent: number;
  firstStartMs: number;
  startMs: number;
  programMb: number;
  /** Size of the empty and of the filled database, or null without one. */
  databaseMb: number[] | null;
  data: string;
  requests: string;
  requestsPerSecond: number;
  medianMs: number;
  slowestPercentMs: number;
  heavyCpuPercent: number;
  cpuMsPerRequest: number;
}

export interface DesktopResult {
  memoryMb: number;
  ownProcessMb: number;
  cpuPercent: number;
  windowMs: number;
  packageMb: number;
  installedMb: number;
}

export interface HelperResult {
  name: string;
  kind: string;
  memoryMb: number;
  ownDataMb: number;
  cpuPercent: number;
  threads: number;
  programMb: number;
}

export interface AppResult {
  /** Commit of the server and the helpers. The packages of the desktop apps did not record one. */
  commit?: string;
  server?: ServerResult;
  desktop?: DesktopResult;
  helpers?: HelperResult[];
}

export const performance = data as Omit<typeof data, "apps"> & { apps: Record<string, AppResult> };

export function appResult(name: string): AppResult {
  const result = performance.apps[name];
  if (!result) throw new Error(`src/data/performance.json has no app "${name}"`);
  return result;
}

export const megabytes = (value: number) =>
  `${value < 10 ? Number(value.toFixed(1)) : Math.round(value)} MB`;

export const duration = (milliseconds: number) =>
  milliseconds >= 1000
    ? `${(milliseconds / 1000).toFixed(1)} s`
    : `${Math.round(milliseconds)} ms`;

export const count = (value: number) => value.toLocaleString("en-US");
