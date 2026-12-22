---
layout: post
category: animation
title: ETC Mosaic MSC 4 Show Controller Teardown
---
![ETC Unison Mosaic Show Controller, a DIN rail enclosure with MIDI, serial, and DMX terminals on the upper tier and inputs, Ethernet, and power on the lower tier](/images/ETC_Mosaic_MSC4_Teardown/enclosure.jpg)

The ETC Unison Mosaic Show Controller (MSC) is a DIN rail lighting controller for permanent installations. It plays back shows programmed in Mosaic Designer and triggers them from its clock, digital and analog inputs, serial, MIDI, or the network. Inside, it's a Pharos Controls design, and it hides a mystery: a 4-position DIP switch that no manual mentions.<!--more-->

ETC launched Unison Mosaic in 2009 "in an agreement with Pharos Architectural Controls Limited" (<a href="https://www.etnow.com/news/2009/6/etc-introduces-unison-mosaic-show-control-line" target="_blank" rel="noopener">ETNow</a>), and ETC <a href="https://www.etcconnect.com/About/News/ETC-Strengthens-Architectural-Controls-Portfolio-with-the-Acquisition-of-Pharos-Architectural-Controls.aspx" target="_blank" rel="noopener">acquired Pharos</a>, "the designer and manufacturer behind ETC's Mosaic product family", in February 2026. The MSC is the ETC version of the Pharos LPC, and the MSC 4 maps to the Pharos LPC 4 in ETC's <a href="https://support.etcconnect.com/ETC/Architectural/Mosaic/Mosaic_Designer_2/Mosaic_to_Pharos_Translation_Guide" target="_blank" rel="noopener">translation guide</a>.

Per ETC's <a href="https://www.ecm-sa.ch/media/mosaic_show_controller_datasheet_revp_1.pdf" target="_blank" rel="noopener">MSC datasheet</a> (Rev R), the MSC comes as an MSC 1, MSC 2, or MSC 4, with 512, 1,024, or 2,048 output channels. Every model has the same two DMX ports, 10/100 Ethernet, RS-232/485, MIDI in and out, eight digital/analog inputs, and an astronomical clock. It runs from 9 to 48 VDC or PoE (802.3af, Class 2) and draws 4 W typical, 7 W maximum.

Impatient readers can skip straight to the [block diagram](/ETC-Mosaic-MSC4-Teardown/#system-architecture) or the [DIP switch speculation](/ETC-Mosaic-MSC4-Teardown/#the-dip-switch).

## Enclosure

The MSC sits in an eight-unit-wide aluminum DIN rail enclosure, 90 x 144 x 58 mm per the datasheet. The upper tier carries MIDI IN and OUT, the RS-232/485 terminal, and DMX 1 and DMX 2. The lower tier has the eight input terminals, the Ethernet jack, and the 9 to 48 VDC power plug. A USB-B port, a pinhole reset button, and the memory card slot round it out.

The eight status LEDs (Active, Ethernet, USB, MIDI, Serial, Inputs, DMX, and Output) and the ETC logo light through the front label and are invisible until lit. In the photo below, I'm shining a flashlight through the label from behind with the enclosure apart to show where they are.

![Front label lit from behind with a flashlight, showing the eight status LED windows and the ETC logo](/images/ETC_Mosaic_MSC4_Teardown/label_backlit.jpg){: style="width: 50%; display: block; margin: 0 auto;"}

## Board Overview

There are two boards. The main board's silkscreen reads "PHAROS CONTROLS LPC-EVO REV3". A front panel board ("LPC Top Board - Rev 2/1") carries the USB-B port, the reset button, the status LEDs and light pipe, and the DIP switch. Its flex tail plugs into the main board.

### Main Board

{% include annotated_image.html
   image="/images/ETC_Mosaic_MSC4_Teardown/main_board_top.jpg"
   alt="ETC Mosaic MSC main board, a Pharos LPC-EVO REV3, showing the NXP i.MX353 processor, Micron DRAM and NAND, PIC24 co-processor, DP83848 Ethernet PHY, PoE circuitry, two MAX485 DMX transceivers with optocouplers and an isolated DC/DC converter, MIDI and serial interfaces, and the input terminals"
   hotspots='[
     {"x":49.5,"y":49.4,"label":"i.MX353","desc":"NXP (Freescale) i.MX353 applications processor, ARM1136J(F)-S at 532 MHz","url":"https://www.nxp.com/products/i.MX351"},
     {"x":33.7,"y":49.4,"label":"DRAM","desc":"Micron DRAM"},
     {"x":36.2,"y":62.5,"label":"MT29F2G08ABAEA","desc":"Micron 2 Gbit NAND flash"},
     {"x":14.1,"y":49.4,"label":"SD card","desc":"Memory card slot for show data. ETC ships the MSC with a 2 GB card."},
     {"x":21.8,"y":69.7,"label":"PIC24HJ64GP204","desc":"Microchip PIC24HJ64GP204 co-processor","url":"https://www.microchip.com/en-us/product/PIC24HJ64GP204"},
     {"x":4.6,"y":68.2,"label":"J8","desc":"Unpopulated 5-pin footprint by the PIC24, presumably its programming header"},
     {"x":11.9,"y":68.7,"label":"AD8544","desc":"Analog Devices AD8544 quad op-amp, presumably conditioning the analog inputs","url":"https://www.analog.com/en/products/ad8544.html"},
     {"x":37.9,"y":71.6,"label":"AD8544","desc":"Analog Devices AD8544 quad op-amp, presumably conditioning the analog inputs","url":"https://www.analog.com/en/products/ad8544.html"},
     {"x":4.2,"y":79.3,"label":"74HC595","desc":"74HC595 shift register"},
     {"x":34.1,"y":92.6,"label":"Inputs","desc":"Eight digital/analog/contact inputs, each paired with a ground"},
     {"x":30.9,"y":33.8,"label":"DS3231","desc":"Analog Devices (Maxim) DS3231 real-time clock with integrated TCXO","url":"https://www.analog.com/en/products/ds3231.html"},
     {"x":7.7,"y":34.1,"label":"Coin cell","desc":"CR2032 backup battery for the real-time clock"},
     {"x":12.7,"y":18.8,"label":"MIDI IN","desc":"5-pin DIN MIDI input"},
     {"x":27.7,"y":18.8,"label":"MIDI OUT","desc":"5-pin DIN MIDI output"},
     {"x":17.5,"y":29.6,"label":"PC400","desc":"Sharp PC400 photocoupler for the MIDI input"},
     {"x":43.6,"y":11.9,"label":"Serial","desc":"RS-232/485 terminal"},
     {"x":52.5,"y":19.2,"label":"LTC1387","desc":"Analog Devices (Linear Technology) LTC1387 RS-232/RS-485 transceiver","url":"https://www.analog.com/en/products/ltc1387.html"},
     {"x":43.4,"y":26.3,"label":"J4","desc":"12-pin header, likely JTAG for the i.MX353"},
     {"x":46.1,"y":31.6,"label":"Front panel","desc":"Flex connector for the front panel board"},
     {"x":72.2,"y":13.0,"label":"DMX 1","desc":"DMX 1 terminal"},
     {"x":86.8,"y":13.0,"label":"DMX 2","desc":"DMX 2 terminal"},
     {"x":70.3,"y":31.4,"label":"MAX485","desc":"Maxim MAX485 RS-485 transceiver for DMX 1","url":"https://www.analog.com/en/products/max485.html"},
     {"x":83.9,"y":31.4,"label":"MAX485","desc":"Maxim MAX485 RS-485 transceiver for DMX 2","url":"https://www.analog.com/en/products/max485.html"},
     {"x":61.5,"y":18.8,"label":"Optocoupler","desc":"Dual high-speed optocoupler on the DMX path"},
     {"x":61.5,"y":26.3,"label":"Optocoupler","desc":"Dual high-speed optocoupler on the DMX path"},
     {"x":76.3,"y":31.4,"label":"Optocoupler","desc":"Dual high-speed optocoupler on the DMX path"},
     {"x":95.2,"y":30.5,"label":"IU0505SA","desc":"XP Power IU0505SA isolated DC/DC converter: 5 V out at 400 mA, 1.0 kVDC isolation","url":"https://www.xppower.com/portals/0/pdfs/SF_IU.pdf"},
     {"x":95.8,"y":18.5,"label":"JP1","desc":"DMX isolation jumper. Fitted ties the DMX ports to the controller ground, the factory default."},
     {"x":58.9,"y":66.6,"label":"DP83848","desc":"TI (National) DP83848 10/100 Ethernet PHY","url":"https://www.ti.com/lit/gpn/DP83848I"},
     {"x":72.7,"y":77.8,"label":"MagJack","desc":"TE RJ45 jack with integrated magnetics"},
     {"x":86.9,"y":63.7,"label":"TPS23753A","desc":"TI TPS23753A PoE powered device interface and flyback controller","url":"https://www.ti.com/product/TPS23753A"},
     {"x":85.0,"y":50.4,"label":"POE70P-12L","desc":"Coilcraft POE70P-12L PoE flyback transformer"},
     {"x":87.2,"y":90.4,"label":"Power input","desc":"9 to 48 VDC input"},
     {"x":91.6,"y":73.1,"label":"RN202","desc":"Schaffner RN202 common-mode choke on the DC input"},
     {"x":69.0,"y":57.5,"label":"LM5575","desc":"TI LM5575 6 to 75 V, 1.5 A buck regulator for the DC input","url":"https://www.ti.com/product/LM5575"},
     {"x":68.2,"y":46.6,"label":"Inductor","desc":"47 uH inductor for the LM5575"}
   ]'
%}

The underside of the main board has no components, only a dense via field under the i.MX353, exposed gold strips along the edges where the board slides into the enclosure, and an "08/21" sticker that's probably a build date. The words "BOTTOM MASK" are in exposed copper near the input terminals, presumably a layer label that was meant to stay in the CAD files.

![Underside of the main board, with the PHAROS CONTROLS LPC-EVO REV3 silkscreen](/images/ETC_Mosaic_MSC4_Teardown/main_board_bottom.jpg)

### Front Panel Board

The front panel board is a flex circuit bonded to a rigid stiffener, with a tail that runs straight to the main board's connector. The stiffener side faces the front label and carries the eight LEDs in a black light pipe, the DIP switch, the reset button, and the USB-B port, along with the handwritten "M4" that comes up again in the DIP switch section.

![Front panel board with the USB-B port, reset button, DIP switch, and LED light pipe](/images/ETC_Mosaic_MSC4_Teardown/front_panel_board.jpg)

Flipped over, the flex side is the nicest-looking part of the controller. The traces fan out elegantly from the tail to the LED, switch, and USB pins, and the through-hole parts are soldered from this side. The USB footprint at the far left is a dual footprint: the four signal pins and two shell tabs of the fitted USB-B are soldered, and the six empty gold rings around them are for an alternate connector.

![Underside of the front panel board, a gold flex circuit with traces fanning out from the integrated flex tail to the LED, switch, and USB pads, marked LPC Top Board - Rev 2/1, Pharos Architectural Controls](/images/ETC_Mosaic_MSC4_Teardown/front_panel_flex_bottom.jpg)

## Processor and Memory

The main processor is an NXP (Freescale) i.MX353, a 532 MHz ARM1136J(F)-S applications processor. It's the i.MX35 variant without the 2.5D GPU. The <a href="https://www.nxp.com/products/i.MX351" target="_blank" rel="noopener">i.MX35 family</a> launched in 2009, the same year as Mosaic, and NXP now lists it as End of Life. That presumably means a redesign of the Mosaic controller series is due, if ETC hasn't done one already.

Next to it are a Micron DRAM and a Micron MT29F2G08ABAEA 2 Gbit NAND. Show data lives on the SD card, and ETC ships the MSC with a 2 GB card.

![NXP i.MX353 applications processor](/images/ETC_Mosaic_MSC4_Teardown/imx353.jpg){: style="width: 75%; display: block; margin: 0 auto;"}

## Co-processor

A Microchip PIC24HJ64GP204 sits beside the i.MX353. ETC's <a href="https://support.etcconnect.com/ETC/Architectural/Mosaic/Mosaic_Controllers/Mosaic_Controller_Error_Codes" target="_blank" rel="noopener">error code list</a> confirms it has a job of its own: Serial and Input LEDs on solid means "coprocessor failure". Two AD8544 quad op-amps nearby give eight amplifiers, presumably one for each of the eight inputs.

![Microchip PIC24HJ64GP204 co-processor](/images/ETC_Mosaic_MSC4_Teardown/pic24.jpg){: style="width: 75%; display: block; margin: 0 auto;"}

## DMX Interface

Each DMX port has its own MAX485 transceiver, separated from the logic by dual high-speed optocouplers, with an XP Power IU0505SA isolated DC/DC converter (<a href="https://www.xppower.com/portals/0/pdfs/SF_IU.pdf" target="_blank" rel="noopener">datasheet</a>) powering the DMX side. Per ETC's install guide, the ports are by default not isolated from the controller's ground. Removing jumper JP1, just right of the DMX ports, makes them "optically isolated from the MSC's internal circuitry although not from each other". On this unit, JP1 is fitted.

## Serial and MIDI

An LTC1387 handles RS-232 and RS-485 on the 3-pin serial terminal. A Sharp PC400 photocoupler isolates the MIDI input, as the MIDI spec requires.

## Ethernet and Power

A TI DP83848 PHY drives a TE MagJack. A TI TPS23753A PoE interface and flyback controller with a Coilcraft POE70P-12L transformer powers the board from the network. The 9 to 48 VDC input goes through a Schaffner RN202 common-mode choke to a TI LM5575 buck regulator, rated for 6 to 75 V input. A DS3231 real-time clock with a CR2032 backup battery keeps time for the astronomical triggers.

## The DIP Switch

![APEM 4-position DIP switch on the front panel board, all positions off, with M4 handwritten beside it](/images/ETC_Mosaic_MSC4_Teardown/dip_switch.jpg){: style="width: 75%; display: block; margin: 0 auto;"}

The front panel board carries an APEM 4-position DIP switch with no silkscreen at all. All four positions are off, and each one is wired through the flex cable to the main board.

None of ETC's or Pharos's install guides, datasheets, or Mosaic knowledge base articles mention it. The only documented internal setting is JP1. So what is this DIP switch for?

Here's the fun possibility: it might set the model. A few clues that potentially suggest this:

* ETC says an MSC 1 can't be upgraded to an MSC 2 because "the output count limitation is hard coded to the circuit board on the inside and cannot be changed once it is set" (<a href="https://support.etcconnect.com/ETC/Architectural/Mosaic/Mosaic_Controllers/Can_Mosaic_Show_Controllers_Channel_Counts_be_Upgraded%3F" target="_blank" rel="noopener">ETC</a>).
* The MSC 1, 2, and 4 share the same enclosure, I/O, and two DMX ports, and ETC's <a href="https://support.etcconnect.com/ETC/Architectural/Mosaic/Mosaic_Controllers/Mosaic_Controller_Recovery_from_SD_Card" target="_blank" rel="noopener">recovery procedure</a> uses one firmware file, lpc.app, for all of them.
* The switch is on the front panel board, next to the reset button.
* All four positions are off on an MSC 4, which would fit "no limit" as the default.
* Someone wrote "M4" on the board right next to it.

If that's what it does, the MSC range is one board sold at three prices, set by four switches. See [Rule of Acquisition #239](/Rules-of-Acquisition/): "Never be afraid to mislabel a product."

It could just as easily be a service or factory reset mode, a factory test setting, or nothing at all. If you have an MSC 1 or MSC 2, I'd love to know how its switches are set.

## System Architecture

The block diagram below shows how the major components *probably* interconnect, inferred from datasheet-typical usage and component placement, not verified traces.

```mermaid
graph LR
    classDef mcu fill:#e8985c,stroke:#333,color:#fff,font-weight:bold
    classDef coproc fill:#f5c9a3,stroke:#333,color:#333,font-weight:bold
    classDef ic fill:#f5f0eb,stroke:#999,color:#333
    classDef conn fill:#dcedc8,stroke:#558b2f,color:#333,stroke-width:2px
    classDef storage fill:#fff3e0,stroke:#e65100,color:#333,stroke-width:2px
    classDef display fill:#ede7f6,stroke:#4527a0,color:#333,stroke-width:2px
    classDef power fill:#ffebee,stroke:#c62828,color:#333,stroke-width:2px

    subgraph PWR["Power"]
        DC(["9-48 VDC In"]):::conn --> CMC["Common-mode Choke<br/>RN202"]:::power --> BUCK["Buck Reg<br/>LM5575"]:::power
        POE["PoE PD + Flyback<br/>TPS23753A"]:::power
        ISO["Isolated DC/DC<br/>IU0505SA"]:::power
    end

    subgraph CORE["Processing"]
        CPU["Applications Processor<br/>i.MX353"]:::mcu
        DRAM(["DRAM<br/>Micron"]):::storage <--> CPU
        NAND(["NAND<br/>MT29F2G08"]):::storage <--> CPU
        SD(["SD Card<br/>Show Data"]):::storage <--> CPU
        PIC["Co-processor<br/>PIC24HJ64GP204"]:::coproc <--> CPU
        RTC["RTC<br/>DS3231"]:::ic <--> CPU
        FP["Front Panel<br/>LEDs, Reset, USB, DIP"]:::display <-->|flex| CPU
    end

    subgraph IO["Triggers"]
        IN(["8 Inputs"]):::conn --> OPA["Op-amps<br/>AD8544 x2"]:::ic --> PIC
        SER(["RS-232/485"]):::conn <--> LTC["Transceiver<br/>LTC1387"]:::ic <--> CPU
        MIDI(["MIDI In/Out"]):::conn <--> PC4["Photocoupler<br/>PC400"]:::ic <--> CPU
    end

    subgraph NET["Ethernet"]
        RJ(["RJ45 MagJack"]):::conn <--> PHY["10/100 PHY<br/>DP83848"]:::ic <--> CPU
        RJ -.->|PoE| POE
    end

    subgraph DMX["DMX"]
        OPTO["Optocouplers x3"]:::ic
        X1["RS-485 Xcvr<br/>MAX485"]:::ic --> D1(["DMX 1"]):::conn
        X2["RS-485 Xcvr<br/>MAX485"]:::ic --> D2(["DMX 2"]):::conn
    end

    CPU --> OPTO
    OPTO --> X1
    OPTO --> X2
    ISO -.->|isolated 5 V| X1
    ISO -.->|isolated 5 V| X2
```

<div style="display:flex;flex-wrap:wrap;gap:8px;margin-top:6px;font-size:0.8em;font-family:sans-serif;">
  <span style="background:#e8985c;color:#fff;font-weight:bold;border:1px solid #333;padding:2px 8px;border-radius:3px;">Processor</span>
  <span style="background:#f5c9a3;color:#333;font-weight:bold;border:1px solid #333;padding:2px 8px;border-radius:3px;">Co-processor</span>
  <span style="background:#f5f0eb;color:#333;border:1px solid #999;padding:2px 8px;border-radius:3px;">Integrated Circuit</span>
  <span style="background:#ffebee;color:#333;border:2px solid #c62828;padding:2px 8px;border-radius:3px;">Power</span>
  <span style="background:#dcedc8;color:#333;border:2px solid #558b2f;padding:2px 8px;border-radius:3px;">Connector</span>
  <span style="background:#ede7f6;color:#333;border:2px solid #4527a0;padding:2px 8px;border-radius:3px;">Display / Switch</span>
  <span style="background:#fff3e0;color:#333;border:2px solid #e65100;padding:2px 8px;border-radius:3px;">Storage</span>
</div>

## Design Notes

The MSC is a conservative, long-lived design: a 2009-era i.MX35, a PIC24 co-processor, and through-hole DIP-8 MAX485s on the DMX ports. The DMX isolation hardware is all there, but ships bypassed by JP1, which matches ETC's advice for driving the isolated inputs most DMX receivers have.

One board serving the whole MSC 1, 2, and 4 range (and the Pharos LPC) makes sense for a product built in modest volumes. How it knows which one it is remains the open question.

## Resources

* Unison Mosaic Show Controller datasheet (Rev R) - <a href="https://www.ecm-sa.ch/media/mosaic_show_controller_datasheet_revp_1.pdf" target="_blank" rel="noopener">ETC</a>
* Unison Mosaic hardware installation guide (Rev I) - <a href="https://ltb.no/media/multicase/documents/etc/mosaic/00_unison_mosaic_hardware_installationguide_revi.pdf" target="_blank" rel="noopener">ETC</a>
* Mosaic controller knowledge base - <a href="https://support.etcconnect.com/ETC/Architectural/Mosaic/Mosaic_Controllers" target="_blank" rel="noopener">ETC</a>
* Pharos LPC datasheet - <a href="https://dl.pharoscontrols.com/documentation/datasheets_specifications/designer/Pharos_Designer_LPC_Datasheet.pdf" target="_blank" rel="noopener">Pharos</a>

## Disclaimer

This analysis is based entirely on visual inspection, component identification, and datasheet research. The block diagrams and interconnections are inferred from datasheet-typical usage patterns and the physical placement of components on the PCB, not from verified traces. Some assumptions are almost certainly wrong.

This is a hobbyist exercise in engineering curiosity, not a competitive analysis or a criticism of ETC's or Pharos's engineering.
