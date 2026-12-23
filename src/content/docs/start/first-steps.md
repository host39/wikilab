---
title: Your First Steps
description: A calm order for a first homelab, from one spare computer to one useful service.
---

Go slowly. One service that you understand is worth more than ten that you copied.

## A Good Order

1. **Install Linux on the spare computer.** [Debian](https://www.debian.org/) is a common choice for servers and the one [infraflow](https://github.com/host39/infraflow) uses. You do not need a desktop on it.
2. **Reach it from your own computer** with SSH, and use a key instead of a password.
3. **Install [Docker](../../tools/platform/docker/).** Many self-hosted projects publish a ready-made container image, so you install them all in much the same way.
4. **Run one light service.** [Navidrome](../../tools/media/navidrome/) for music or [Radicale](../../tools/planning/radicale/) for calendars are small and need no separate database.
5. **Break it and repair it.** Delete the container, start it again and check that your data is still there. Then restore it from a copy.
6. **Make it reachable from outside, privately.** [Tailscale](../../tools/access/tailscale/) connects your own devices without opening anything to the internet.

:::tip
Do not open ports on your router for a first homelab. Everything above works without it.
:::

## When You Want More

Read through the [tools](../../tools/) and choose by what you miss, not by what looks impressive. When you run several services, setting them up by hand becomes tiring. That is the time to look at [Ansible](../../tools/platform/ansible/) and at [infraflow](https://github.com/host39/infraflow), which sets up a whole homelab from text files.

## Planned Guides

Longer guides on hardware, software choices, memory, video conversion and power use [are planned](https://github.com/host39/wikilab/issues/6). [Tell us](../../about/contribute/) which one you need first.
