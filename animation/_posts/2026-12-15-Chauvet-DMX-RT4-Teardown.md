---
layout: post
category: animation
title: Chauvet DMX-RT4 DMX Recorder Teardown
---
![Chauvet DMX-RT4 DMX recorder/player enclosure, top panel with OLED window, four buttons, status LEDs, and four trigger terminal blocks](/images/Chauvet_DMX-RT4_Teardown/enclosure_front.jpg)

The Chauvet DMX-RT4 is the successor to the [DMX-RT](/Chauvet-DMX-RT-Teardown/). It still records a DMX512 show from a console and plays it back on its own, but it adds four trigger inputs, audio playback, USB-C file transfer, and the ability to be triggered over DMX.<!--more-->

Per Chauvet's <a href="https://www.chauvetdj.com/wp-content/uploads/2023/02/DMX_RT4_UM_Rev1.pdf" target="_blank" rel="noopener">DMX-RT4 user manual</a> (Rev. 1), it stores shows and MP3 or WAV audio on 32 GB of onboard memory. Each of the four triggers can play a show, an audio file, or both, with its own priority, delay, and interrupt rules. A DMX Trigger Option lets a DMX signal at a set address trigger the four scenes. Files go on and off the unit over USB-C, where it shows up on a PC as a mass storage device. It runs from a 12 VDC external supply and draws 1 W (0.03 A at 120 V) per Chauvet's spec table.

Like the DMX-RT post, this is a look at the hardware: what's on the board, how the pieces fit together, and what that tells us about how it works. Impatient readers can [skip straight to the block diagram.](/Chauvet-DMX-RT4-Teardown/#system-architecture)

## Enclosure

The DMX-RT4 keeps the DMX-RT's construction: a black stamped sheet-metal box with an integrated mounting flange, now 4.8 x 3.2 x 1.5 in (122 x 81 x 38 mm) per the manual. The top face has an OLED display behind a window, four buttons (MENU, UP, DOWN, ENTER), and four status LEDs: REC/PLAY, DMX IN/TRIGGER, POWER, and SD ACTIVITY.

One end carries the DC jack and four 3-pin pluggable terminal blocks for the triggers. The other end has the DMX IN and DMX OUT XLRs, a 3.5 mm audio out jack, and the USB-C port.

![DMX-RT4 connector end with DMX IN and DMX OUT XLRs, 3.5 mm audio out jack, and USB-C port](/images/Chauvet_DMX-RT4_Teardown/enclosure_rear.jpg)

## Board Overview

Where the DMX-RT used two boards, the DMX-RT4 puts everything on one. The silkscreen reads "DMX&MP3-Play-V11 2022.08.13". The front panel (OLED, buttons, and status LEDs) connects through a 7-pin header labeled DIS. I didn't trace that interface.

![DMX-RT4 main board installed in the lower half of the enclosure](/images/Chauvet_DMX-RT4_Teardown/board_in_chassis.jpg)

{% include annotated_image.html
   image="/images/Chauvet_DMX-RT4_Teardown/board_top.jpg"
   alt="Chauvet DMX-RT4 main board top view showing the Artery AT32F403ARCT7 microcontroller under a Chauvet V1.0 sticker, VLSI VS1003B audio decoder, MK SD NAND, two 3PEAK 75176E RS-485 transceivers, Omron relay, TD 601 optocouplers, MP1482DS buck converter, and the trigger terminal blocks"
   hotspots='[
     {"x":53.0,"y":63.8,"label":"AT32F403ARCT7","desc":"Artery AT32F403ARCT7: Arm Cortex-M4F microcontroller, up to 240 MHz, 256 KB flash, LQFP64. Covered by a CHAUVET V1.0 sticker.","url":"https://www.arterychip.com/en/product/AT32F403A.jsp"},
     {"x":66.7,"y":64.3,"label":"8 MHz crystal","desc":"Crystal marked 8.000 JSK, presumably the MCU main oscillator"},
     {"x":35.9,"y":70.3,"label":"5-pin header","desc":"5-pin header by the MCU, presumably the SWD programming port"},
     {"x":38.9,"y":44.0,"label":"VS1003B","desc":"VLSI Solution VS1003B: MP3/WMA/WAV/MIDI decoder with a stereo DAC and earphone driver, LQFP48","url":"https://www.vlsi.fi/fileadmin/datasheets/vs1003.pdf"},
     {"x":39.4,"y":56.3,"label":"12.288 MHz crystal","desc":"VS1003B clock. 12.288 MHz is the typical XTALI in the VS1003 datasheet."},
     {"x":34.3,"y":20.0,"label":"Audio out","desc":"3.5 mm audio out jack (silkscreen Phone)"},
     {"x":24.2,"y":27.4,"label":"MKDN256GCL-ZA","desc":"MK SD NAND (silkscreen SD). 256 Gbit, which matches the 32 GB of onboard memory Chauvet lists."},
     {"x":18.7,"y":17.1,"label":"USB-C","desc":"USB-C port for mass storage file transfer and firmware updates"},
     {"x":16.7,"y":33.7,"label":"ESD array","desc":"Six-lead part marked UL26 under an ESD silkscreen label, presumably USB ESD protection"},
     {"x":10.6,"y":37.7,"label":"onsemi diode","desc":"onsemi diode marked B2L1 near the USB-C port"},
     {"x":16.7,"y":85.7,"label":"DC jack","desc":"12 VDC input"},
     {"x":18.7,"y":76.0,"label":"Input diodes","desc":"SS210 Schottky diode and a second diode marked LE beside the DC jack, presumably reverse polarity and transient protection"},
     {"x":11.3,"y":58.3,"label":"MP1482DS","desc":"MPS MP1482DS synchronous step-down converter with a 10 uH inductor (marked 100), generating the 5 V rail","url":"https://www.monolithicpower.com/en/mp1482.html"},
     {"x":12.1,"y":46.9,"label":"1117C-2.5","desc":"1117C 2.5 V linear regulator (silkscreen 2V5), presumably for the VS1003B core supply"},
     {"x":76.8,"y":68.0,"label":"1117C-3.3","desc":"1117C 3.3 V linear regulator (silkscreen 3V3) for the MCU and logic"},
     {"x":53.5,"y":16.6,"label":"DMX OUT","desc":"DMX OUT, female XLR"},
     {"x":77.8,"y":16.6,"label":"DMX IN","desc":"DMX IN, male XLR"},
     {"x":70.5,"y":44.9,"label":"75176E","desc":"3PEAK TP75176E RS-485 transceiver (U5)","url":"https://datasheet4u.com/download/1318218/TP75176E.html"},
     {"x":77.1,"y":44.9,"label":"75176E","desc":"3PEAK TP75176E RS-485 transceiver (U11)","url":"https://datasheet4u.com/download/1318218/TP75176E.html"},
     {"x":73.4,"y":37.7,"label":"T1, T2","desc":"Two six-lead parts marked 62 above the transceivers. Not identified."},
     {"x":84.8,"y":41.7,"label":"G6K-2F-Y","desc":"Omron G6K-2F-Y 5 VDC relay: DPDT, single-side stable, surface mount. D7 beside it is presumably the coil flyback diode.","url":"https://omronfs.omron.com/en_US/ecb/products/pdf/en-g6k.pdf"},
     {"x":71.5,"y":56.3,"label":"TD 601","desc":"TD 601 4A29 optocoupler on the DMX path (U3)"},
     {"x":76.8,"y":56.3,"label":"TD 601","desc":"TD 601 4A29 optocoupler on the DMX path (U4)"},
     {"x":80.8,"y":56.3,"label":"TD 601","desc":"TD 601 4A29 optocoupler on the DMX path (U8)"},
     {"x":86.9,"y":57.7,"label":"Unmarked block","desc":"Unmarked part beside the DMX optocouplers, presumably the isolated supply for the DMX side"},
     {"x":70.7,"y":76.6,"label":"DIS connector","desc":"7-pin front panel connector for the OLED, buttons, and LEDs"},
     {"x":31.3,"y":81.1,"label":"TD 601 (trigger 1)","desc":"TD 601 4A29 optocoupler for trigger 1 (U2)"},
     {"x":47.5,"y":81.1,"label":"TD 601 (trigger 2)","desc":"TD 601 4A29 optocoupler for trigger 2 (U6)"},
     {"x":64.1,"y":81.1,"label":"TD 601 (trigger 3)","desc":"TD 601 4A29 optocoupler for trigger 3 (U12)"},
     {"x":79.3,"y":81.1,"label":"TD 601 (trigger 4)","desc":"TD 601 4A29 optocoupler for trigger 4 (U13)"},
     {"x":55.6,"y":92.0,"label":"Trigger terminals","desc":"Four 3-pin pluggable terminal blocks. Per the manual, each has a 12 VDC, 100 mA output and two signal pins."}
   ]'
%}

## Microcontroller

The DMX-RT4 replaces the DMX-RT's GD32F103 with an **Artery AT32F403ARCT7**, again hidden under a Chauvet "V1.0" sticker. It's a big step up: a 240 MHz Cortex-M4F against the DMX-RT's 108 MHz Cortex-M3, per Artery's <a href="https://www.arterychip.com/en/product/AT32F403A.jsp" target="_blank" rel="noopener">product page</a>. That's a lot for DMX recording alone, but the headroom makes sense once the MCU also streams audio, runs the OLED menu, handles four triggers, and acts as a USB mass storage device.

![AT32F403ARCT7 under the Chauvet V1.0 sticker](/images/Chauvet_DMX-RT4_Teardown/mcu_with_sticker.jpg){: style="width: 75%; display: block; margin: 0 auto;"}

![Artery AT32F403ARCT7 marking, with the sticker removed](/images/Chauvet_DMX-RT4_Teardown/mcu_closeup.jpg){: style="width: 75%; display: block; margin: 0 auto;"}

## Audio

Audio comes from a **VLSI Solution VS1003B** MP3 decoder (<a href="https://www.vlsi.fi/fileadmin/datasheets/vs1003.pdf" target="_blank" rel="noopener">datasheet</a>). The MCU feeds it file data over SPI, and it decodes and drives the 3.5 mm jack. Its 12.288 MHz crystal and dedicated 1117C 2.5 V core regulator match the datasheet's typical operating conditions.

![VLSI Solution VS1003B MP3 decoder](/images/Chauvet_DMX-RT4_Teardown/vs1003b.jpg){: style="width: 75%; display: block; margin: 0 auto;"}

## Storage

The micro SD slot is gone. In its place is a soldered-down **MK MKDN256GCL-ZA** SD NAND: flash with a built-in SD controller, so the firmware still treats it as a card (the menu even offers "Format SD Card"). 256 Gbit matches the 32 GB Chauvet lists. Files go on and off only through USB-C mass storage.

![MK MKDN256GCL-ZA SD NAND](/images/Chauvet_DMX-RT4_Teardown/sd_nand.jpg){: style="width: 75%; display: block; margin: 0 auto;"}

## DMX Interface

The DMX-RT shared one 75176E between both XLRs. The DMX-RT4 has two, so it can listen to DMX IN while driving DMX OUT. That's what makes the DMX Trigger Option possible. An **Omron G6K-2F-Y** DPDT relay (<a href="https://omronfs.omron.com/en_US/ecb/products/pdf/en-g6k.pdf" target="_blank" rel="noopener">datasheet</a>) sits beside them. There's no termination resistor near it, and its NO, NC, and COM contacts all have traces, so it most likely switches DMX OUT between the output transceiver and a direct pass-through from DMX IN. That could be as simple as passing DMX through when the unit is unpowered, or while you program a sequence on the console before recording it, with the same input stream then used to trigger the RT4. I no longer have the unit to confirm this, so treat it as an educated guess.

## Isolation

Three TD 601 optocouplers separate the DMX transceivers from the MCU, as on the DMX-RT. An unmarked block beside them is presumably the isolated supply for the DMX side.

## Triggers

Each trigger input gets its own TD 601 optocoupler. Per the manual, each 3-pin terminal carries a 12 VDC, 100 mA output for powering the trigger and two signal pins.

## Power Supply

An **MPS MP1482DS** buck converter now makes the 5 V rail, replacing the DMX-RT's 7805, which turned more than half its input power into heat. 1117C regulators follow for 3.3 V logic and the 2.5 V audio core. Chauvet lists 1 W consumption.

## System Architecture

The block diagram below shows how the major components *probably* interconnect, inferred from datasheet-typical usage and component placement, not verified traces. The AT32F403ARCT7 sits at the center. The isolation barrier runs through the three DMX optocouplers and the unmarked supply block, and each trigger has its own optocoupler.

```mermaid
graph LR
    classDef mcu fill:#e8985c,stroke:#333,color:#fff,font-weight:bold
    classDef ic fill:#f5f0eb,stroke:#999,color:#333
    classDef conn fill:#dcedc8,stroke:#558b2f,color:#333,stroke-width:2px
    classDef storage fill:#fff3e0,stroke:#e65100,color:#333,stroke-width:2px
    classDef display fill:#ede7f6,stroke:#4527a0,color:#333,stroke-width:2px
    classDef power fill:#ffebee,stroke:#c62828,color:#333,stroke-width:2px

    subgraph PWR["Power"]
        DC(["DC In<br/>Barrel Jack"]):::conn --> SCH["Input Protection<br/>SS210 + diode"]:::power --> BUCK["5 V Buck<br/>MP1482DS"]:::power
        BUCK --> LDO33["3.3 V Linear Reg<br/>1117C-3.3"]:::power
        BUCK --> LDO25["2.5 V Linear Reg<br/>1117C-2.5"]:::power
        BUCK --> ISO["Isolated Supply<br/>unmarked"]:::power
    end

    subgraph LOGIC["Logic"]
        MCU["Cortex-M4F MCU<br/>AT32F403ARCT7"]:::mcu
        NAND(["Show + Audio Storage<br/>MKDN256GCL SD NAND"]):::storage <-->|SD| MCU
        USB(["USB-C"]):::conn <-->|USB FS| MCU
        DISP["OLED + Buttons<br/>+ 4 LEDs"]:::display <-->|DIS header| MCU
        AUD["MP3 Decoder<br/>VS1003B"]:::ic
        JACK(["Audio Out<br/>3.5 mm"]):::conn
        MCU -->|SPI| AUD --> JACK
    end

    subgraph TRIG["Triggers x4"]
        TERM(["Trigger In<br/>3-pin Terminals"]):::conn
        TOPTO["Optocouplers x4<br/>TD 601 4A29"]:::ic
    end

    subgraph FIELD["DMX Isolated Side"]
        OPTO["Optocouplers x3<br/>TD 601 4A29"]:::ic
        XIN["RS-485 Xcvr (in)<br/>3PEAK 75176E"]:::ic
        XOUT["RS-485 Xcvr (out)<br/>3PEAK 75176E"]:::ic
        K1["DPDT Relay<br/>Omron G6K-2F-Y"]:::ic
        XLRIN(["DMX IN<br/>XLR"]):::conn
        XLROUT(["DMX OUT<br/>XLR"]):::conn
    end

    LDO33 -.->|3.3 V| MCU
    LDO25 -.->|2.5 V core| AUD
    ISO -.->|isolated| XIN
    ISO -.->|isolated| XOUT
    MCU <-->|"RX / TX / EN"| OPTO
    OPTO <--> XIN
    OPTO <--> XOUT
    XLRIN --> XIN
    XOUT --> K1
    XLRIN -.->|"pass-through?"| K1
    K1 --> XLROUT
    TERM --> TOPTO -->|"trigger 1-4"| MCU
```

<div style="display:flex;flex-wrap:wrap;gap:8px;margin-top:6px;font-size:0.8em;font-family:sans-serif;">
  <span style="background:#e8985c;color:#fff;font-weight:bold;border:1px solid #333;padding:2px 8px;border-radius:3px;">MCU</span>
  <span style="background:#f5f0eb;color:#333;border:1px solid #999;padding:2px 8px;border-radius:3px;">Integrated Circuit</span>
  <span style="background:#ffebee;color:#333;border:2px solid #c62828;padding:2px 8px;border-radius:3px;">Power</span>
  <span style="background:#dcedc8;color:#333;border:2px solid #558b2f;padding:2px 8px;border-radius:3px;">Connector</span>
  <span style="background:#ede7f6;color:#333;border:2px solid #4527a0;padding:2px 8px;border-radius:3px;">Display / Switch</span>
  <span style="background:#fff3e0;color:#333;border:2px solid #e65100;padding:2px 8px;border-radius:3px;">Storage</span>
</div>

## File Format

Chauvet doesn't publish the DMX-RT4's file formats either. The show data is mostly similar to the [DMX-RT's format](/Chauvet-DMX-RT-Teardown/#file-format). The trigger configuration is a bit more complex.

<!-- TODO: show file layout and differences from the DMX-RT .COD format -->

<!-- TODO: trigger configuration scheme -->

## Design Notes

The DMX-RT4 is a clear generational step from the DMX-RT, and most of the changes map directly to new features. The second transceiver enables DMX triggering. The VS1003B and its 2.5 V rail add audio. The AT32F403A's USB interface and the soldered SD NAND replace the card slot with USB mass storage. Four optocoupled inputs replace the single trigger.

The two-board stack has become a single board, the 7805 has become a buck converter, and the GD32F103 has become a faster AT32F403A. Each looks like a sensible cost and capability decision.

Isolation on the DMX side carries over from the DMX-RT, and the optocoupled triggers are a nice touch for an input that may sit at the end of a long cable run in an installation.

## Resources

* DMX-RT4 User Manual (Rev. 1) - <a href="https://www.chauvetdj.com/wp-content/uploads/2023/02/DMX_RT4_UM_Rev1.pdf" target="_blank" rel="noopener">Chauvet</a>
* AT32F403A product page - <a href="https://www.arterychip.com/en/product/AT32F403A.jsp" target="_blank" rel="noopener">Artery</a>
* VS1003 datasheet - <a href="https://www.vlsi.fi/fileadmin/datasheets/vs1003.pdf" target="_blank" rel="noopener">VLSI Solution</a>
* G6K relay datasheet - <a href="https://omronfs.omron.com/en_US/ecb/products/pdf/en-g6k.pdf" target="_blank" rel="noopener">Omron</a>
* MP1482 product page - <a href="https://www.monolithicpower.com/en/mp1482.html" target="_blank" rel="noopener">MPS</a>
* Chauvet DMX-RT teardown - [the predecessor](/Chauvet-DMX-RT-Teardown/)

## Disclaimer

This analysis is based entirely on visual inspection, component identification, and datasheet research. The block diagrams and interconnections are inferred from datasheet-typical usage patterns and the physical placement of components on the PCB, not from verified traces. Some assumptions are almost certainly wrong.

This is a hobbyist exercise in engineering curiosity, not a competitive analysis or a criticism of Chauvet's engineering.
