---
title: Start With Hardware You Own
description: How to tell whether an old laptop or desktop is enough for a first homelab, and what it costs to leave it on.
---

You do not have to buy a server to begin. Use something you already have, find out what you really run on it, and buy later if you still need to.

## What You Could Use

| Device | Good for a start because | Watch out for |
| --- | --- | --- |
| An old laptop | Uses little power, is quiet, and its battery carries it through a short power cut | A worn or swollen battery is a fire risk. Take it out if you can, and never leave a swollen one plugged in |
| An old desktop | Room for more memory and more disks | Often uses more power when idle, and can be loud |
| A small single-board computer | Uses very little power | Less memory, and some software is not made for its processor |
| The computer you use every day | Costs nothing to try | Services stop when you switch it off |

## What to Check First

1. **Is it 64-bit?** Most self-hosted software is published for 64-bit processors only.
2. **How much memory does it have?** Memory usually runs out first. 4 GB is enough to learn with and to run a few light services. With 8 GB you can run something heavier. The makers of [Immich](../../tools/media/immich/), for example, ask for at least 6 GB.
3. **Is there a solid-state drive?** The system and databases feel much faster on one. Large files such as films can stay on a hard disk.
4. **Can you connect it by cable?** Wi-Fi works for trying things out. A network cable is steadier for something that runs all day.
5. **Is there anything on it that you still need?** Installing a server system normally erases the disk.

## Do You Need a Graphics Card?

For most services, no. Two uses benefit from one.

- **Converting video while you watch.** Many processors already have a graphics chip that can do this. [Jellyfin](../../tools/media/jellyfin/) can use it.
- **Running AI models at home.** This is the case where a separate card makes a large difference, and it is not where a beginner has to start.

## What Electricity Costs

A device that stays on all year uses about 8.8 kWh for every watt it draws. Measure yours with a plug-in power meter, then multiply by the price on your own bill.

| Average draw | Energy in a year | At 0.30 per kWh |
| --- | --- | --- |
| 10 W | 88 kWh | 26 |
| 30 W | 263 kWh | 79 |
| 60 W | 526 kWh | 158 |
| 100 W | 876 kWh | 263 |

These are calculations, not measurements, and 0.30 is only an example price in any currency. They show why the newest hardware is not always the better deal. A new machine that draws 20 W less saves about 175 kWh a year, which at this price is about 53. If it costs 500, it takes more than nine years to pay for itself.

## Next Step

[Install something small and see how it feels](../first-steps/).
