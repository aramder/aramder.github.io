---
layout: post
category: misadventures
title: wadamesh-lcars - an LCARS Skin for the LilyGo T-Deck
---
![The wadamesh-lcars home screen in the desktop simulator: clock, radio, RAM, unread and GPS widgets in LCARS fields, with the colored sidebar and top elbow](/images/wadamesh_LCARS/sim-home.png){: style="width: 75%; display: block; margin: 0 auto;"}

wadamesh-lcars is an LCARS-style skin for [wadamesh](https://github.com/ALLFATHER-BV/wadamesh){:target="_blank"}, the touchscreen MeshCore firmware, on the LilyGo T-Deck and T-Deck Plus. It's a follow-up of sorts to the [Anytone LCARS graphics](/Anytone-LCARS/), except this time the whole interface gets the treatment, not just the wallpaper.<!--more-->

It's an unofficial fan fork. Everything that isn't the skin (the mesh, chat, map, apps, settings and the supported boards) is wadamesh's work. The source, releases and build notes are on [GitHub](https://github.com/aramder/wadamesh-lcars){:target="_blank"}, and it installs from the browser at [aramd.net/wadamesh-lcars/install](https://aramd.net/wadamesh-lcars/install/){:target="_blank"}.

## Screens

The firmware's desktop simulator runs the real UI on a computer at the T-Deck's 320x240, which makes for clean screenshots. In the LCARS build its demo network is crewed by the Enterprise-D. The last one is from a T-Deck Plus, since the hardware details (radio, keyboard) only show up on the real board.

{% include gallery.html cols="2" ratio="4/3" group="wadamesh-lcars-screens"
   images="/images/wadamesh_LCARS/sim-home.png, /images/wadamesh_LCARS/sim-chats.png, /images/wadamesh_LCARS/sim-data.png, /images/wadamesh_LCARS/sim-tenforward.png, /images/wadamesh_LCARS/sim-settings.png, /images/wadamesh_LCARS/device-hardware.png"
   alts="Home widgets, The chats list, A direct message with Data, The Ten Forward room, Settings, The device page on a T-Deck Plus"
%}

## What's Different

The LCARS look lives under Settings > Theme, and it's the default on this build. It pairs best with Night mode.

- **Colors:** the LCARS Classic palette from [TheLCARS.com](https://www.thelcars.com){:target="_blank"}, used with the author's permission, on a plain black ground.
- **Frame:** the top-left elbow with a segmented bar across the top, and the navigation as a sidebar of colored blocks.
- **Type:** Antonio, a condensed face in the LCARS style, for all Latin text and the clocks.
- **Controls and fields:** pill buttons with black text, and Home widgets and Settings groups as square fields marked by a colored bar.
- **Boot sequence:** an LCARS frame builds in from black, the Starfleet Command seal draws in and turns into the wadamesh mark, then the bars wipe away and the UI fades up. Tap to skip it.

The firmware underneath is otherwise unchanged. All of the skin sits behind a `WADA_LCARS` build flag that only the `LilyGo_TDeck_lcars` environment sets, so every other wadamesh board in the repository still builds stock wadamesh. The on-device update check and over-the-air updates are turned off in this build, so an official release can't install over the skin; updates go over USB.

The skin costs 62,288 bytes of flash over the stock T-Deck build (3,971,865 against 3,909,577 bytes), most of it the Antonio fonts. That still leaves about 89 KB free in each 3.875 MB app slot.

## Hardware

Today the skin builds only for the T-Deck and T-Deck Plus. The Plus is the board it was built and tested on; the plain T-Deck runs the same firmware, minus the GPS, but I haven't tested it. Other 320x240 touch boards that share the left sidebar layout (Heltec V4 with TFT, Heltec V4-R8, RAK WisMesh Tap V2, Seeed Wio Tracker L2) are likely portable, but each would need its own build and a test on the hardware. Larger screens, e-paper boards and the boards without a touch sidebar would need a different frame.

## Installing

![The wadamesh-lcars browser installer: an LCARS frame with an install button, the procedure, and the release details](/images/wadamesh_LCARS/installer.png)

The installer page is one button that always flashes the latest release, over USB-C from Chrome or Edge on a computer (it uses Web Serial, which Firefox and Safari don't have). Plug in the T-Deck, press Install and pick the port. Leaving "Erase device" unticked keeps your settings, contacts and chats.

{% include lcars-button.html url="https://aramd.net/wadamesh-lcars/install/" label="Install wadamesh-lcars" code="aramd.net/wadamesh-lcars/install" new_tab="true" %}

Back up first, with Settings > Backups > Export on the device. That file holds your node's private key, so keep it private. If the T-Deck doesn't show up as a port, switch it off, hold the trackball down while switching it back on, and try again.

Every release on the [Releases page](https://github.com/aramder/wadamesh-lcars/releases){:target="_blank"} also carries the `.bin` files and checksums for esptool or the other browser flashers, and the [README](https://github.com/aramder/wadamesh-lcars#readme){:target="_blank"} covers building it with PlatformIO and running the desktop simulator.

## Credits

- LCARS was designed by Michael Okuda, graphic designer and scenic art supervisor on Star Trek: The Next Generation. This skin exists because of his work.
- wadamesh by [ALLFATHER-BV](https://github.com/ALLFATHER-BV){:target="_blank"} and contributors, GPL-3.0-or-later, built on [MeshCore](https://github.com/meshcore-dev/MeshCore){:target="_blank"}.
- The LCARS Classic palette and its role assignments are from [TheLCARS.com](https://www.thelcars.com){:target="_blank"}, used with permission. No CSS, HTML or images from that site are used; the firmware draws everything itself with LVGL.
- Antonio by The Antonio Project Authors, under the SIL Open Font License 1.1.
- LCARS and STAR TREK are trademarks of CBS Studios Inc. This is a non-commercial fan work and isn't affiliated with or endorsed by CBS Studios or Paramount.
