---
title: Do You Need a Homelab?
description: What a homelab is, who gets something out of it, and who is better off without one.
---

A homelab is a computer at home that runs services for you, all day or whenever you need them. It can keep your photos, play your films, hold your passwords or simply be a place to learn. It does not have to be big, new or expensive. For many people it is one old laptop on a shelf.

## What People Use It For

| You want to | Look at |
| --- | --- |
| Back up the photos on your phone | [Immich](../../tools/media/immich/) or [Ente](../../tools/media/ente/) |
| Watch your own films and listen to your own music | [Jellyfin](../../tools/media/jellyfin/) and [Navidrome](../../tools/media/navidrome/) |
| Keep files the same on all your devices | [Nextcloud](../../tools/files/nextcloud/) or [Syncthing](../../tools/files/syncthing/) |
| Find a letter you scanned two years ago | [Paperless-ngx](../../tools/files/paperless-ngx/) |
| Control lights and heating | [Home Assistant](../../tools/life/home-assistant/) |
| Learn how servers and networks work | [Your first steps](../first-steps/) |

## Who It Helps

- **You are curious.** You like to find out how things work, and a broken evening project does not ruin your week.
- **You want your data at home.** You would rather look after your own photos and documents than leave them with a company.
- **You want to practice.** A homelab is a safe place to learn Linux, networks and containers, because nobody else depends on it at first.

## Who May Not Need One

- **You want something that just works.** A paid service comes with people who fix it at night. In a homelab that person is you.
- **You only want to save money.** Hardware, electricity, spare disks and your own hours all count. [Work out the electricity](../hardware-you-own/#what-electricity-costs) before you decide.
- **You need one small thing.** To share a folder between two computers, [Syncthing](../../tools/files/syncthing/) on both of them is enough. No server is needed.

:::caution[Backups come first]
A homelab that holds the only copy of your photos is a risk, not a backup. Keep at least one more copy on another device, and one somewhere other than your home. Try to restore from it before you rely on it.
:::

## Next Step

If this sounds like you, [see whether a computer you already own is enough](../hardware-you-own/). It usually is.
