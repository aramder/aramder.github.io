---
layout: page
title: About
permalink: /about/
lcars_record: true
---

<div class="classic-only" markdown="1">

### Hello! I'm Aram Dergevorkian

![Portrait of Aram Dergevorkian, smiling, wearing a headlamp, in front of a red sculpture frame](/images/profile_portrait.jpg){: style="max-width: 360px; width: 100%; display: block; margin: 0 auto;"}

</div>

<!-- LCARS mode: the same facts as a personnel record. Hidden in the classic look. -->
<section class="lx-only lx-record" aria-label="Personnel record">
  <header class="lx-record-head">
    <span class="lx-record-kind">Personnel record</span>
    <span class="lx-record-stardate">Stardate <span data-stardate>{{ site.time | date: "%Y.%-j" }}</span></span>
  </header>
  <h2 class="lx-record-name">Aram Dergevorkian</h2>

  <div class="lx-record-body">
    <figure class="lx-record-photo">
      <img src="/images/profile_portrait.jpg" alt="Portrait of Aram Dergevorkian, smiling, wearing a headlamp, in front of a red sculpture frame">
      <figcaption><span>Image</span> <span>November 29, 2026</span></figcaption>
    </figure>

    <dl class="lx-record-fields">
      <div style="--c: var(--lx-orange)"><dt>Name</dt><dd>Aram Dergevorkian</dd></div>
      <div style="--c: var(--lx-butterscotch)"><dt>Assignment</dt><dd>Electrical engineer, mixed signal design</dd></div>
      <div style="--c: var(--lx-african-violet)"><dt>Post</dt><dd><a href="https://aws.amazon.com/blogs/quantum-computing/announcing-the-opening-of-the-aws-center-for-quantum-computing/" target="_blank">Amazon Center for Quantum Computing</a></dd></div>
      <div style="--c: var(--lx-bluey)"><dt>Location</dt><dd>Pasadena, California</dd></div>
      <div style="--c: var(--lx-lilac)"><dt>Tour of duty</dt><dd>December 2024 &ndash; present</dd></div>
      <div style="--c: var(--lx-almond)"><dt>Secondary post</dt><dd>Owner, <a href="https://www.luminavolt.com/" target="_blank">Luminavolt LLC</a>, since 2022</dd></div>
      <div style="--c: var(--lx-dusty-mauve)"><dt>Specializations</dt><dd>Mixed signal design, spacecraft instrument electronics, animatronics and show control</dd></div>
    </dl>
  </div>

  <h2>Service record</h2>
  <ol class="lx-service" reversed>
    <li><span class="lx-service-dates">2024 &ndash; present</span><span class="lx-service-org">Amazon Center for Quantum Computing</span><span class="lx-service-role">Electrical engineer, mixed signal design.</span></li>
    <li><span class="lx-service-dates">2023 &ndash; present</span><span class="lx-service-org">Los Angeles Live Steamers Railroad Museum</span><span class="lx-service-role">Member. The only fully signal controlled scale railroad in the United States.</span></li>
    <li><span class="lx-service-dates">2022 &ndash; present</span><span class="lx-service-org">Luminavolt LLC</span><span class="lx-service-role">Electronics consulting: animatronics and control systems for live entertainment, and custom electronics for product development.</span></li>
    <li><span class="lx-service-dates">2016 &ndash; 2024</span><span class="lx-service-org">Jet Propulsion Laboratory</span><span class="lx-service-role">Intern from 2016, full time from 2021. Electronics for spaceborne Earth science instruments:<span class="lx-service-item"><b>SBG OTTER</b> High speed interface board that connects the sensor electronics to the main processing board of a sweeping thermal infrared imager that maps Earth's surface temperature in eight wavelength bands.</span><span class="lx-service-item"><b>EZIE MEM</b> Eight channel FPGA based spectrometer, with 22 MHz of bandwidth per channel, for a 118 GHz microwave radiometer that maps the electrical currents behind the aurora.</span><span class="lx-service-item"><b>PREFIRE</b> Low power stepper motor driver, built from upscreened industrial and automotive grade parts, that precisely points the mirror of a thermal infrared spectrometer measuring the heat Earth's poles lose to space.</span></span></li>
    <li><span class="lx-service-dates">2017 &ndash; 2018</span><span class="lx-service-org">Artistic Entertainment Services</span><span class="lx-service-role">Part time. Managed production of TwinkleWorks LED lighting products and assembled UL 508A industrial control panels.</span></li>
    <li><span class="lx-service-dates">2011 &ndash; 2019</span><span class="lx-service-org">La Ca&ntilde;ada Flintridge Tournament of Roses Association</span><span class="lx-service-role">Electronics and construction teams, and the board of directors. Designed and built a new animatronic control system.</span></li>
  </ol>

  <h2>Personnel notes</h2>
</section>

<script>
  // The record's stardate is the visitor's date in the format of the 2009 film:
  // the year, a point, then the day of the year (2026.361 is December 27, 2026).
  (function () {
    var el = document.querySelector('[data-stardate]');
    if (!el) return;
    // Date.UTC keeps the day count exact across daylight saving changes.
    var d = new Date(), y = d.getFullYear();
    el.textContent = y + '.' + (Date.UTC(y, d.getMonth(), d.getDate()) - Date.UTC(y, 0, 0)) / 86400000;
  })();
</script>

I'm an Electrical Engineer at the <a href="https://aws.amazon.com/blogs/quantum-computing/announcing-the-opening-of-the-aws-center-for-quantum-computing/" target="_blank">Amazon Center for Quantum Computing</a> in Pasadena, California. I've been working there as a mixed signal designer since December 2024.

Since 2022, I've also been running <a href="https://www.luminavolt.com/" target="_blank">Luminavolt LLC</a>, my electronics consulting business. My work spans animatronics and control systems for live entertainment, as well as custom electronics design for product development applications.

Previously, I had worked at the <a href="https://www.jpl.nasa.gov/" target="_blank">Jet Propulsion Laboratory</a>, starting in 2016 as an intern and transitioning to full time in 2021. My most recent project before my departure in 2024 was designing the instrument Command and Data Handling system for the <a href="https://sbg.jpl.nasa.gov/" target="_blank">Surface Biology and Geology</a> mission's TIR (Thermal InfraRed) satellite's OTTER (Orbiting Terrestrial Thermal Emission Radiometer) instrument. From approximately 2021 through 2024, I worked on the MEM (Microwave Electrojet Magnetogram) instrument for the EZIE (<a href="https://ezie.jhuapl.edu/" target="_blank">The Electrojet Zeeman Imaging Explorer</a>) mission as the Digital Backend Electronics Cognizant Engineer. From 2016 to 2021, I worked on low power instrument control applications, culminating in the delivery of the Command and Data Handling, and Motor Electronics assemblies for the PREFIRE (<a href="https://prefire.ssec.wisc.edu/" target="_blank">Polar Radiant Energy in the Far-InfraRed Experiment</a>) CubeSat as Motor Electronics Cognizant Engineer.

In late 2023, I joined the <a href="https://lalsrm.org/" target="_blank">Los Angeles Live Steamers Railroad Museum</a>. The railroad is unique in that it's the only fully signal controlled scale railroad in the United States.

From 2011 to 2019, I volunteered with the <a href="https://lcftra.org/" target="_blank">La Cañada Flintridge Tournament of Roses Association</a>, serving on the electronics and construction teams as well as the board of directors. Over nearly ten years, my work ranged from hydraulic and mechanical construction to electronics, including the complete design and assembly of a <a href="https://aramd.net/animation-2019">new animatronic control system</a> and a data logger for the float's hydrostatic drive.

From 2017 to 2018 I worked part time at <a href="http://www.aescreative.com/" target="_blank">Artistic Entertainment Services</a> developing <a href="http://aramd.net/TwinkleWorks/">TwinkleWorks</a> LED lighting products. The scope of my work also involved UL 508A industrial control panel work for various entertainment industry applications.

From 2015 to 2016, I worked on UCLA's ELFIN (<a href="https://elfin.igpp.ucla.edu/" target="_blank">Electron Losses and Fields Investigation</a>) CubeSat. As part of the communications subsystem team, I tested the spacecraft's prototype and flight radios, performed antenna testing in the field, and aided in tests between spacecraft models and UCLA's ground station.

<p class="classic-only">A current resume can be found <a href="https://aramd.net/documents/Aram_Dergevorkian_Resume_20250112.pdf" target="_blank">here</a>.</p>

<div class="lx-only">
{% include lcars-button.html url="https://aramd.net/documents/Aram_Dergevorkian_Resume_20250112.pdf" label="Full service record" code="Resume, PDF" new_tab="true" %}
</div>
