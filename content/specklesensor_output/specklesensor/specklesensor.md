![](_page_0_Picture_1.jpeg)

![](_page_0_Picture_2.jpeg)

Semester Project

# **Discrete Photodetector Array Approach to High-Bandwidth Vibration Sensing**

Sam Sulaimanov

*1 st supervisor*

Prof. Dr. Christian Holz Sensing, Interaction & Perception Lab ETH Zürich

*2 nd supervisor*

Paul Streli

Sensing, Interaction & Perception Lab ETH Zürich

January 6th, 2024

#### **Sam Sulaimanov**

*Discrete Photodetector Array Approach to High-Bandwidth Vibration Sensing* Semester Project, January 6th, 2024 Supervisors: Prof. Dr. Christian Holz and Paul Streli

# **ETH Zürich**

Department of Computer Science, ETH Zürich Universitätstrasse 6 8092 Zürich

# **Discrete Photodetector Array Approach to High-Bandwidth Vibration Sensing**

# Sam Sulaimanov

Sensing, Interaction & Perception Lab Department of Computer Science, ETH Zürich ssamir@ethz.ch

![](_page_2_Picture_3.jpeg)

Figure 1. Left: the final assembled discrete photodetector in a test housing. Middle: Front view of the detector with IR bandpass filter. Right: Rendered PCB.

# <span id="page-2-1"></span>**ABSTRACT**

Camera imaging sensors - placed adjacent to a surface diffusing the collimated light of a laser - can be used to sense the resulting surface dependent speckle pattern. The pattern oscillates if the surface oscillates, leading to the possibility of remote vibrometry. While cameras are low cost, easy to use and highly sensitive, they have relatively low frame-rate and thus are a poor choice of sensor for high rate oscillations. The present work explores the creation of a device to increase the measurement bandwidth while maintaining the sensitivity an off the shelf imaging sensor can provide. To this end, a high gain low noise amplifier array has been designed with a bandwidth of 1 kHz. The array amplifies the currents of a grid of 3x3 photodiodes which is then low pass filtered and digitized using a high rate ADC. Tests were conducted to measure the ability of the device to detect laser speckles. Discrete IR lasers, with different beam patterns, and IR dot projectors were evaluated and a detection limit is defined. We also find that using multiple discrete laser beams illuminating a vibrating piezo disc, and the area around it, increases the signal to noise ratio measureably. The hardware design files and software implementation are available on Github [1](#page-2-0) .

# **Keywords**

laser speckle; remote vibrometry; speckle detection; photodiode array

# **INTRODUCTION**

Vibration sensing enables condition monitoring and predictive maintenance of industrial equipment by detecting mechanical faults before catastrophic failure occurs. Critical applications include monitoring of rotating machinery, bearings, and industrial robots, where unexpected downtime can result in significant production losses. Higher frequency vibrations are of particular interest [\[5\]](#page-9-0).

Typically, a vibration sensor is physically coupled to a designated surface of a machine using adhesive or glue. However, this brings the burden of cable management onto the user. Wireless sensors need their batteries replaced once in a while and require a receiving station. These limitations motivate the need for a vibration sensor that is easier to install and maintain and capable of monitoring many instances of equipment at once.

Some monitoring approaches use microphones installed centrally in the room, using sound as a proxy for vibration. Many microphones are required to distinguish sounds coming from different sources. Remote video cameras can be used to record vibrations [\[8\]](#page-9-1) when aimed at a fiducial marking. Many objects can fit in the field of view of a camera and can thus be monitored.

While cameras offer a non-contact and simple method for vibration sensing, they're limited to detecting macroscopic (resolution limited) and low-frequency (frame-rate limited) vibrations. In order to measure microscopic vibrations, we can exploit the speckle patterns that an optically rough sur-

<span id="page-2-0"></span><sup>1</sup><https://github.com/bitmorse/specklesensor>

face produces (surface height variations on the order of laser wavelength) when laser light (like from a laser pointer) hits it.

When the laser light is reflected and scattered by the optically rough surface, it produces a locally unique and stationary interference pattern. This pattern, known as a speckle pattern, results from the superposition of coherent light waves with different path lengths due to the surface's microscopic imperfections. The resulting speckle pattern can be observed on any imaging plane at a distance from the surface. To capture this pattern one can expose the bare image sensor (without lens) of any camera to the reflected and scattered light.

When the surface is mechanically deformed, the imperfections are altered, causing the pattern to change as well. If the surface is translated under the laser light, the pattern appears to shift.

In this work, we exploit this phenomenon for high speed remote vibration sensing. Our approach exceeds the bandwidth limitations of camera-based vibration sensing by capturing speckle patterns with an array of discrete high-speed photodetectors arranged in a 3x3 grid - essentially a discrete image sensor. The novel discrete image sensor combines the advantages of remote, non-contact sensing with the ability to capture vibrations at a higher sampling rate than conventional cameras.

To implement this concept, we designed and built the analog photo-detectors on a custom printed circuit board (PCB).

The performance of the hardware was assessed in experiments using laser modules and a laser dot projector at 850 nm, with surface reflectivity being a critical factor in detection quality. A key finding was that multiple aligned laser sources could be used simultaneously without degrading the signal quality, enabling easier aiming from a distance.

Hardware design parameters like pixel size and sensitivity were empirically deduced by using a reference the Raspberry Pi™ HQ camera 12.3 MP (IR filter and objective lens removed) as a reference image sensor.

Detection of genuine speckle patterns was verified through comparative testing against non-coherent LED illumination, which produced no detectable vibration signal.

Our discrete sensor has a bandwidth of 1 kHz exceeding the maximum sampling rate of conventional cameras by an order of magnitude. Our sensor has a comparable sensitivity to the reference sensor.

#### **Contributions**

The work in this semester project makes the following contributions.

- High-bandwidth discrete sensor. Developed 1.5 kHz singlesupply bandwidth sensor, surpassing conventional cameras by order of magnitude.
- Sensitivity optimization. Achieved comparable sensitivity to a reference camera sensor while maintaining high bandwidth.
- Laser setups. Produced a variety of low cost laser projector and discrete laser module setups.

• SNR improvement. If the sensors sensitivity is high enough for sensing one lasers backscattered light, then increasing the laser beam count improves SNR.

# **RELATED WORK**

The work in this thesis is related to Laser Speckle Imaging, Laser Doppler Vibrometry and Laser Speckle Vibrometry.

# **Laser Speckle Imaging**

Laser speckle imaging analyses the interference patterns generated when coherent light from a laser, scatters off an optically rough surface. These "speckles" can be captured by any photosensitive surface - and most commonly - a camera image sensor. The mean speckle size is an important parameter, as the pixels of the image sensor must be smaller in order to resolve a pattern. The speckle size is a statistical property of the interference pattern and depends on the laser wavelength, sensor-to-surface distance and illuminated area. Cloud [\[3\]](#page-9-2) defines the speckle size as "the center-to-center spacing of adjacent dark or adjacent light spots in the speckle pattern".

It can be expressed approximately:

Mean speckle size 
$$\approx \lambda \cdot \frac{d}{\sqrt{a}}$$

where:

- λ is the wavelength of the laser light,
- *d* is the distance from the scattering surface to the observation plane,
- *a* is the diameter or size of the illuminated area (e.g. laser spot area).

Hu et al. [\[7\]](#page-9-3) show that the size of the speckle is not impacted by the structure of the laser beam. Using multiple lasers increases the illuminated area and reduces the speckle size. [10](#page-12-0)

Speckle size can be tuned without changing *d* or *a* by defocused imaging, proposed by Heikkinen and Schajer [\[6\]](#page-9-4). They use a de-focused telephoto lens to optically change *d* and show that the resulting speckle pattern is comparable if *d* was changed physically. The method has an additional advantage of sampling a larger speckle field and capturing more light, important for weaker signals.

Laser speckle imaging is simple to implement and does not require significant hardware, which motivates this semester project. Yan et al. [\[12\]](#page-9-5) developed "LaserShoes," a system using a USB webcam and Raspberry Pi mounted on shoes to classify ground textures based on speckle patterns. They evaluated different laser wavelengths and achieved accurate surface recognition with a compact, low-cost system. Chan et al. [\[2\]](#page-9-6) measured liquid characteristics (e.g., milk fat content) using smartphone LIDAR to image speckles, though many frames were needed due to the low power of the LIDAR laser.

#### **Laser Doppler Vibrometry**

Laser Doppler Vibrometry (LDV) measures an objects velocity by detecting the Doppler shift in the frequency of reflected coherent light. The measurement setup required is more complex as it involves mixing the emitted and back scattered laser

light to detect a beat frequency, which if proportional to the velocity [\[9\]](#page-9-7). LDV offers high precision and can measure large vibrations, but the complex setup makes it costly and challenging to scale. Speckle noise is a known limitation in LDV, caused by random phase shifts in scattered light due to surface roughness. Addressing this noise often requires advanced signal processing [\[9\]](#page-9-7).

# **Laser Speckle Vibrometry**

Laser Speckle Vibrometry detects vibrations from changes in the speckle pattern over time. Unlike LDV, it is much simpler, requiring only at least 1 photodiode or camera to capture intensity changes.

Veber et al. [\[11\]](#page-9-8) used a single photodiode with a spatial mask and telephoto lens. Their system was able to measure vibrations at distances up to 50 m using a high power (1.5 W) laser. It detected oscillations of a sheet of paper exposed to sound pressure at 50 dB up to 5 kHz. On the other hand, Streli et al. [\[10\]](#page-9-9) demonstrated a camera-based method using a 200 FPS camera with laser pointer modules to detect finger taps on a surface. However, the limitations of camera frame rates restrict detection to lower frequencies.

Speckle vibrometry is effective for small-amplitude vibrations (including translation and pitch) but struggles with vibrations parallel to the laser beam (where LDV excels). Its simplicity and cost-effectiveness make it an attractive alternative to LDV for lower-cost applications.

#### **IMPLEMENTATION**

#### **System Design**

Backscattered light from an object hit by a laser, like a speckle pattern, is typically very low in intensity. How low depends on the situation.

The light intensity *I<sup>b</sup>* at a distance *d* is proportional to the laser power and decays quadratically with distance and can be calculated using a simplified model:

$$I_b = \frac{P \cdot \rho}{2\pi d^2},\tag{1}$$

where:

- *P* is the power of the incident laser beam, measured in watts (W),
- ρ is the reflectivity of the surface (unitless),
- *d* is the distance from the scattering surface to the photodiode, measured in meters (m).

# **How much current?**

A photodiode converts the backscattered light intensity into current:

$$I_{\text{photo}} = I_b \cdot A_{\text{PD}} \cdot R, \tag{2}$$

where:

• *I<sup>b</sup>* is the incident intensity at distance *d* (W/mm<sup>2</sup> ),

- *A*PD is the area of the photodiode (mm<sup>2</sup> ),
- *R* is the photodiode responsivity (A/W).

Using typical values like *R* = 0.5A/W, *A*PD = 2 mm<sup>2</sup> , *P* = 1 mW and *d* = 0.3 m we are left with tiny photocurrents in the 500 pA range!

To be certain, we conduct a small set of experiments (setup is shown in Figure [7\)](#page-10-0) to measure the current produced by a photodiode exposed to incident laser speckle pattern.

A typical store-bought class 1 red laser pointer has an output power under 0.5mW. Using this laser pointer and the Thorlabs PDA36A2 photodetector (with a photodiode area: *A*PD = 13 mm<sup>2</sup> and same *d* as above), we observe 13 nA of current. This means that we need to at least be able to measure currents on this order of magnitude for class 1 lasers at 30 cm distance.

# **How big a photodiode?**

Can we test if a photodiode of a given size can be sensitive to a speckle pattern in motion? Recall that the sensor must be smaller than the speckle size in order to resolve speckle motion. Using the formula for mean speckle size, assuming a red laser at 650 nm and 30 cm distance, we find the resulting mean size to be around 100 um. This is smaller than common photodiodes. We make the assumption - based on observations of real speckle patterns - that the variance in size is large. That means that some speckles will be on the order of a common small photodiode (1 mm<sup>2</sup> ), meaning that we will be able to sense a variance in intensity when speckles pass over the photodiode.

To validate this assumption, we masked the detector with a 0.9mm x 0.9mm pinhole (poked a hole, then measured it) on copper tape to cover the aperture of the detector (inspired by [\[11\]](#page-9-8)). We set the surface in motion and observed the output on a multimeter as well as on camera. As the speckle oscillated on camera, so did the multimeter output.

With this, we find the most sensitive, small, low cost photodiode on Digikey: the VEMD2704 by Vishay with an area of 1.5 mm<sup>2</sup> .

# **How many photodiodes?**

We know we can detect the speckle pattern translation with 1 photodiode. And while we can calculate the mean speckle size, we have no grasp of its variance with just one photodiode. If we arrange multiple photodiodes in a grid, some of them will see darker spots and some will see lighter spots. This means that given a grid of photodiodes, we can detect the global change in speckle pattern variance.

We use the Raspberry Pi HQ camera sensor to determine the spacing and size of the grid experimentally.

We make the following observations:

• A CMOS sensor pixel is a photodiode and has as determined size.

- We can emulate the output of a larger photodiode by integrating over all pixels over the same area as the larger photodiode.
- The sensor area of the RPI camera is large enough to accommodate 9 VEMD2704 photodiodes (see Figure [4\)](#page-7-0).

Using this knowledge, we record a video of a speckle pattern in motion and cut out the pixels corresponding to a grid of areas the same sizes as the VEMD2704. We establish that an algorithm similar to the one used by Streli et al [\[10\]](#page-9-9) can be used to combine the outputs of the photodiodes in order to create a 1d motion signal. Figure [4](#page-7-0) shows the resulting 1d signal of motion (essentially speckle pattern variance). The section on Signal Processing discusses this in detail.

In fact, in the camera experiments we only simulated a horizontal grid of 3 VEMD2704 photodiodes. Using a 3x3 grid would theoretically allow direction sensing, but this was not tested. A 3x3 grid also increases SNR as we have more samples to compute the speckle variance.

# **Hardware Implementation**

We want a simple and cost effective solution, to amplify and digitize the photodiode signals, that is flexible enough for experimentation. A single amplifier stage is chosen that is directly coupled, through an antialiasing filter, to an analog to digital converter (ADC).

Photodiodes are commonly amplified using a transimpedance amplifier (TIA), or a current to voltage amplifier. Although alternative options exist, such as current integrators like the DDC118, they require more complex setups and control.

The TIA current to voltage gain and bandwidth is defined by the the feedback path.

$$V_{\text{out}} = R_f \cdot I_{\text{in}},\tag{3}$$

where:

- *V*out is the output voltage (V)
- *R<sup>f</sup>* is the feedback resistance (Ω)
- *I*in is the input current (A)

$$f_{-3dB} = \frac{1}{2\pi R_f C_f},\tag{4}$$

where:

- *f*−3dB is the -3dB bandwidth (Hz)
- *R<sup>f</sup>* is the feedback resistance (Ω)
- *C<sup>f</sup>* is the feedback capacitance (F)

We want a gain that supports a good range of AC and DC photocurrent. We assume that we will have 1nA peak-to-peak AC induced by a IR speckle pattern in motion. No analog DC rejection is performed, to keep things simple, so we must account for microamps of potential DC photocurrent. If we

use a 100 MOhm feedback resistor, we can achieve 100 mV AC output. In order to not saturate the opamp with DC current, filtering the input light with an IR bandpass filter is a must. For indoor purposes, there is practically no IR content in typical LED office lighting, though rooms with lots of natural light would still pose problems. From the power vs spectrum graphs of white LEDs, we deduce that at 850nm the VEMD2704 would output around 10nA of current - not saturating our opamp.

The bandpass filter is chosen to be IR at 850nm as that is conveniently where silicon photodiodes are most efficient. Lasers at 850nm are also very common.

To maximise possible bandwidth, we choose a minimal amount of feedback capacitance, which is just the stray capacitance coming from the feedback resistor (0.2 pF). Using the above formula, the amplifier bandwidth is 7.9 kHz.

We now use the feedback path and photodiode parameters in Formula 10 of [\[1\]](#page-9-10), to calculate a required GBW (gain bandwidth product) for guaranteed amplifier stability. We find that we must choose an operational amplifier with more than 1110 kHz of GBW.

For a simple experimental setup, we want to use a Raspberry Pi for data processing, recording and visualisation. Many relatively high speed and low cost ADCs exist for the Raspberry Pi, that are easily read out via Python. The data rates are on the order of 1-10kSPS per channel.

We test two ADCs in this project:

- Waveshare High-Precision AD HAT (ADS1263): 10 channel mux, 1 ADC with 32-Bit resolution, 38400 SPS (total).
- Digilent MCC128: 8 channel mux, 1 ADC with 16-bit resolution, 100 kSPS (total).

Both are multichannel ADCs that use a multiplexer to switch between all channels.

The first ADC was unable to sample at high enough frequencies. The channel switching is controlled via SPI, making it challenging to manage the switching delay and the effective sample rate. This mux also produced a significant amount of noise, even with filtering, which was noted in several GitHub issues reported by users. Only a low sample rate of around 200 Hz was achieved.

The second ADC was then tested, featuring a higher sample rate and advertised synchronous sample readout capability. Unfortunately this ADC inexplicably uses the Pi's 5V supply as its analog reference. However, this is very noisy, with peak-to-peak noise in the millivolt range. To mitigate this issue, a bench power supply was used to power the ADC externally. Stable sampling frequency of 4kHz per channel could be achieved.

We limit the bandwidth of the amplifier stage to 1.5 kHz (half the sample rate of the first ADC) with an RC low pass filter. This is done to prevent aliasing noise in the ADC.

We devise a system block diagram in Figure [2.](#page-6-0)

<span id="page-6-0"></span>![](_page_6_Figure_0.jpeg)

Figure 2. Block diagram

<span id="page-6-1"></span>![](_page_6_Figure_2.jpeg)

Figure 3. Amplifier schematic with equivalent photodiode (VEMD2704) and output filter.

The essential requirements for the op-amps include:

- A minimum of two op-amps in a single package.
- A target price of approximately \$5 per chip.
- JFET input with low input bias current.
- Low noise, low voltage offset and low voltage offset drift.
- Capability to operate on a single power supply.
- To guarantee stability, it must have a GBW of at least 1100 kHz.

The OPA2380 fulfills these requirements and a PCB was designed and built according to the datasheet recommendations. The simplified schematic is given in Figure [3.](#page-6-1)

Particular attention to leakage currents in the feedback path was taken, like the implementation of a guard ring. The guard ring is a low impedance path for any stray AC that might want to make its way into the feedback path of the amp. The PCB is shown in Figure [1](#page-2-1) and contains a modular photodiode array with bandpass filter.

# **Signal Processing**

To convert the 9-channel photodiode array readings into a single vibrometry signal, we compute the inter-channel variance, explained later on. First, we remove common-mode fluctuations by subtracting the instantaneous mean across all channels:

$$s_i(t) = r_i(t) - \frac{1}{n} \sum_{k=1}^{n} r_k(t)$$
 (5)

where *ri*(*t*) is the raw intensity reading from channel *i* and *n* = 9 is the number of channels. We then compute the interchannel variance:

$$V(t) = \frac{2}{n(n-1)} \sum_{i=1}^{n-1} \sum_{j=i+1}^{n} |s_i(t) - s_j(t)|$$
 (6)

This metric quantifies the average magnitude of pairwise intensity differences between spatial channels in the instantaneous speckle pattern. Changes in *V*(*t*) over time indicate surface motion and vibration while being robust to common-mode noise.

Raw data from the ADC was recorded and observed in realtime or processed post-capture. Real-time observations were conducted while simultaneously monitoring the speckle camera and the infrared (IR) camera.

### **Lasers**

Several laser sources were built in different configurations as seen in Figure [12.](#page-13-0) The laser module used for the square array, circular array and single laser measurements is an 850 nm laser (VLM-850-03 by Quarton Inc.). The Realsense D415 Depth Camera (by Intel) has a laser dot projector that can be turned on using the Realsense Viewer Software. To control the amount of laser dots that are output by the Realsense dot projector, an iris diaphragm (Edmund Optics 53906) is used.

Additionally, we reverse engineered the Realsense through visual inspection and found it to look very similar, if not identical, to the BELICE projector module by ams. To confirm this theory, we measured the laser output power with an integrating sphere on optical power meter (the Artifex OPM150) and found a similar nominal output power of 250 mW per module. As a proof of concept for potential future experiments, a small driver circuit was built based on the example in the LT1800 opamp datasheet [\[4\]](#page-9-11).

#### **EVALUATION**

# **Hypotheses**

The primary hypothesis is that the motion of speckle patterns can be effectively visualized using a photodiode array. Additionally, it is hypothesized that the use of multiple lasers will influence the signal-to-noise ratio (SNR) of the measurements.

# **Apparatus**

The custom-designed PCB transmitted its analog signals to an 8-channel Digilent ADC MCC 128 DAQ Hat, which was powered by a 5V low-noise bench power supply. A piezo disc, positioned at a distance of approximately 30 cm, was excited using a signal generator set to produce a sine wave at 133 Hz with a peak-to-peak amplitude of 3 V.

For visual alignment of the lasers, one camera was employed, while another camera was used to monitor the presence of speckles. Both the cameras and the photodiode array were equipped with 8 × 8 × 1 mm bandpass filters at 850 nm with a 40 nm FWHM and a 90% transmission rate (manufacturer: Haian Subei Optical Glass Factory). Data acquisition was

<span id="page-7-0"></span>![](_page_7_Figure_0.jpeg)

Figure 4. Left to right: Peaks show translation of speckle pattern, signifying a change of the inter-channel variance. The speckle pattern on the camera sensor. The camera sensor with an overlayed photodiode grid.

handled by a Raspberry Pi, which recorded the ADC data. Data processing was performed in real time during qualitative experiments or recorded for later post-processing.

### **Procedure**

The initial steps of the evaluation involved SPICE simulations to analyze the Bode plot and transient response of the amplifier, as illustrated in Figure [6.](#page-8-0)

Noise simulations (TI TINA SPICE with models from Texas Instruments [3\)](#page-6-1) predicted the SNR to be 81.6 dB for an output value of approximately 80 mV (corresponding to a 1 nA photocurrent at 1000 kHz). The transient response showed quick settling and no ringing. This demonstrates that the amplifier displayed stable behavior with high gain and SNR. Based on these results, the PCB was layouted, ordered and assembled.

Following the PCB assembly, it was cleaned using isopropyl alcohol (IPA) and compressed air, particularly under the pads of the amplifier section. Removing all flux residue from the PCB was deemed critical to ensure stable operation. All measurements were conducted in a light-controlled environment to minimize interference from external light sources.

To assess the performance of the amplifier qualitatively, a single IR laser was used first. It was aimed at a painted wooden surface while tapping the surface, jumping on the floor or banging the room door shut.

Next, a single laser was aimed at a vibrating piezo disc and the FFT of the 1d signal calculated.

To assess the influence of multiple laser sources, the piezo disc (at 133 Hz) was measured, while lasers in the square array were activated incrementally (Figure [12\)](#page-13-0).

For each configuration, the power spectral density of the interchannel variance signal was calculated, and the SNR was analyzed. The spectral analysis, shown in Figure [5,](#page-8-1) established a positive correlation (*R* <sup>2</sup> = 0.60) between the number of active lasers and the detection SNR. A control measurement with all lasers switched off confirmed that the recorded signals originated from laser speckle patterns.

Additionally, time-domain signals captured by multiple photodiodes were compared to verify that each photodiode detected

phase-shifted signals, which indicated the presence of a moving speckle pattern. An infrared (IR) LED was integrated into the setup to validate that the observed vibrations were dependent on coherent light.

# **RESULTS**

# **Speckle Motion Detection**

The tapping, jumping and banging the door shut events in the experiments all produced a measurable deviation in the computed 1d signal. The piezo disc vibrations consistently and robustly produced a peak in the FFT at the frequency of the signal going into the piezo disc. Strong harmonics were also visible in the FFT when using the piezo disc.

Phase-shifted signals were observed across multiple photodiodes, indicating the presence of a moving speckle pattern. This phase information confirmed that the photodiode array could effectively visualize the dynamic speckle motion. The use of an IR LED further validated that the detected signals originated from laser speckle patterns and not from external light interference. The results confirmed that the motion of speckle patterns was successfully detected using the discrete photodiode array.

# **Signal-to-Noise Ratio (SNR) Analysis**

The SNR analysis, as shown in Figure [5,](#page-8-1) demonstrated a positive correlation between the number of active lasers in the square array and the measurement quality. Incremental activation of the lasers resulted in an improvement in SNR. The power spectral density analysis highlighted the 133 Hz vibration component of the piezo disc, with an R² value of 0.60 indicating a moderately strong relationship between the number of lasers and SNR enhancement.

Control experiments with all lasers turned off verified that the observed signals originated from the laser speckle patterns and not from other sources. These results support the hypothesis that the use of multiple lasers enhances the SNR, improving the sensitivity of the system.

# **Circuit Performance**

The custom-designed PCB and amplifier circuit were validated using SPICE simulations and experimental measurements. The Bode plot in Figure [6](#page-8-0) demonstrated a flat fre-

<span id="page-8-1"></span>![](_page_8_Figure_0.jpeg)

Figure 5. Spectral analysis of a 133 Hz surface vibration under different laser configurations. Top: Power spectral density showing the target frequency component. Bottom: SNR improvement with increasing number of active lasers.

<span id="page-8-0"></span>![](_page_8_Figure_2.jpeg)

Figure 6. Amplifier frequency and phase response.

quency response with high gain, while the transient response shown in SPICE simulations confirmed system stability.

# **Impact of Experimental Parameters**

The experiments revealed several critical factors impacting the measurement results. The PCB required thorough cleaning with IPA and compressed air to eliminate flux residue, as any remaining contaminants introduced noise. Additionally, conducting experiments in a light-controlled environment was essential to prevent saturation of the opamp and ensure reliable data capture. The PCB had to be enclosed in a metal shield to limit the amount of incoming noise. Dot projector alignment, facilitated by cameras, is critical for ensuring consistent speckle patterns and uniform distribution across the photodiode array.

# **Limitations**

The opamp saturated in sunlight, rendering the signal irrecoverable in such conditions. Dot projectors cannot be effectively

used as the reflected light intensity is too low. Furthermore, the bandwidth of the system is limited to 1.5kHz due to the ADCs used.

# **Future Work**

To address the identified limitations and improve the system, several avenues for future work are proposed:

- Higher Bandwidth: Replace the current ADC with one that has a higher sampling rate to increase the system bandwidth and enable detection of faster speckle movements.
- Single Op-amp + MUX: Just use a single opamp with a mux, synchronous with sampling, to reduce system cost.
- Current to Digital Amp: Integrate a current-to-digital amplifier chip, such as the DDC118, to enhance system integration and make the PCB smaller.
- Sensor Vibration Compensation: Mitigate the influence of vibrations from the sensor itself by incorporating an accelerometer to subtract self-induced motion artifacts from the measurements.
- Synchrous Detection: Modulate the laser light with a known reference signal to perform synchronous detection (aka lock-in amplifier) for more robustness against daylight.
- Use Less Photodiodes: Quadrature photodiodes like the OPR5925 that pack 4 photodiodes into 1 SMD package could be used to make the sensor smaller.

#### **ACKNOWLEDGMENTS**

I would like to thank Professor Christian Holz and Paul Streli for the opportunity to work on this project in the Sensing, Interaction & Perception Lab, and for their valuable feedback throughout its development. Their guidance and insights helped shape this work. Special thanks to Dr. Johannes Wüthrich and Raffael Tschui for many helpful discussions and brainstorming sessions that helped chew through ideas. I am also grateful to Jan Hug for his thorough proofreading and suggestions that improved this thesis.

# <span id="page-9-10"></span>**REFERENCES**

- [1] J. Caldwell. 2014. Transimpedance Amplifiers: What Op Amp Bandwidth do I Need? TI E2E Community. (2014). [https://e2e.ti.com/cfs-file/\\_\\_key/](https://e2e.ti.com/cfs-file/__key/telligent-evolution-components-attachments/01-930-00-00-00-66-60-61/Op-Amp-Bandwidth-for-Transimpedance-Amplifiers.pdf) [telligent-evolution-components-attachments/](https://e2e.ti.com/cfs-file/__key/telligent-evolution-components-attachments/01-930-00-00-00-66-60-61/Op-Amp-Bandwidth-for-Transimpedance-Amplifiers.pdf) [01-930-00-00-00-66-60-61/](https://e2e.ti.com/cfs-file/__key/telligent-evolution-components-attachments/01-930-00-00-00-66-60-61/Op-Amp-Bandwidth-for-Transimpedance-Amplifiers.pdf) [Op-Amp-Bandwidth-for-Transimpedance-Amplifiers.pdf](https://e2e.ti.com/cfs-file/__key/telligent-evolution-components-attachments/01-930-00-00-00-66-60-61/Op-Amp-Bandwidth-for-Transimpedance-Amplifiers.pdf) Accessed October 2024.
- <span id="page-9-6"></span>[2] Justin Chan, Ananditha Raghunath, Kelly E. Michaelsen, and Shyamnath Gollakota. 2022. Testing a Drop of Liquid Using Smartphone LiDAR. *Proc. ACM Interact. Mob. Wearable Ubiquitous Technol.* 6, 1, Article 3 (March 2022), 27 pages. DOI: <http://dx.doi.org/10.1145/3517256>
- <span id="page-9-2"></span>[3] Gary Cloud. 2007. Optical Methods in Experimental Mechanics.: Part 27: Speckle Size Estimates. *Experimental Techniques* 31, 3 (May 2007), 19–22. DOI: <http://dx.doi.org/10.1111/j.1747-1567.2007.00201.x>
- <span id="page-9-11"></span>[4] Analog Devices. 2009. LT1800 Datasheet. (2009). [https://www.analog.com/media/en/](https://www.analog.com/media/en/technical-documentation/data-sheets/1800fa.pdf) [technical-documentation/data-sheets/1800fa.pdf](https://www.analog.com/media/en/technical-documentation/data-sheets/1800fa.pdf) Accessed October 2024.
- <span id="page-9-0"></span>[5] Ietezaz Ul Hassan, Krishna Panduru, and Joseph Walsh. 2024. An In-Depth Study of Vibration Sensors for Condition Monitoring. *Sensors* 24, 3 (2024).
- <span id="page-9-4"></span>[6] Juuso Heikkinen and Gary S Schajer. 2020. Remote Surface Motion Measurements Using Defocused Speckle Imaging. *Optics and Lasers in Engineering* 130 (July 2020), 106091. DOI: <http://dx.doi.org/10.1016/j.optlaseng.2020.106091>
- <span id="page-9-3"></span>[7] Xiao-Bei Hu, Ming-Xuan Dong, Zi-Hao Zhu, Wen-Kai Gao, and Carmelo Rosales-Guzmán. 2020. Does the

- structure of light influence the speckle size? *Scientific Reports* 10 (2020), 199. DOI: <http://dx.doi.org/10.1038/s41598-019-56964-0>
- <span id="page-9-1"></span>[8] Rinaldo Paar, Ante Marendic, Ivan Jakopec, and Igor ´ Grgac. 2021. Vibration Monitoring of Civil Engineering Structures Using Contactless Vision-Based Low-Cost IATS Prototype. *Sensors* 21, 23 (2021), 7952. DOI: <http://dx.doi.org/10.3390/s21237952>
- <span id="page-9-7"></span>[9] S. J. Rothberg, M. S. Allen, P. Castellini, D. Di Maio, J. J. J. Dirckx, D. J. Ewins, B. J. Halkon, and others. 2017. An International Review of Laser Doppler Vibrometry: Making Light Work of Vibration Measurement. *Optics and Lasers in Engineering* 99 (December 2017), 11–22. DOI: <http://dx.doi.org/10.1016/j.optlaseng.2016.10.023>
- <span id="page-9-9"></span>[10] Paul Streli, Jiaxi Jiang, Juliete Rossie, and Christian Holz. 2023. Structured Light Speckle: Joint Ego-Centric Depth Estimation and Low-Latency Contact Detection via Remote Vibrometry. , Article 26 (2023), 12 pages. DOI:<http://dx.doi.org/10.1145/3586183.3606749>
- <span id="page-9-8"></span>[11] A. A. Veber, A. Lyashedko, E. Sholokhov, A. Trikshev, A. Kurkov, Y. Pyrkov, A. E. Veber, V. Seregin, and V. Tsvetkov. 2011. Laser Vibrometry Based on Analysis of the Speckle Pattern from a Remote Object. *Applied Physics B* 105, 3 (November 2011), 613–617. DOI: <http://dx.doi.org/10.1007/s00340-011-4585-1>
- <span id="page-9-5"></span>[12] Zihan Yan, Yuxiaotong Lin, Guanyun Wang, Yu Cai, Peng Cao, Haipeng Mi, and Yang Zhang. 2023. LaserShoes: Low-Cost Ground Surface Detection Using Laser Speckle Imaging. (2023), 1–20. DOI: <http://dx.doi.org/10.1145/3544548.3581344>

<span id="page-10-0"></span>![](_page_10_Picture_0.jpeg)

Figure 7. A laser is pointed at a painted wooden surface. A multimeter measured the current from a masked photodiode. A RPI HQ camera is used as a reference to visualise the speckle pattern.

### **APPENDIX**

# **EXPERIMENTAL SETUPS**

This appendix documents the experimental setups used throughout this work. The figures are organized as follows:

- Figures [7](#page-10-0) and [8](#page-11-0) show the initial camera setup used to visualize and validate speckle patterns.
- Figure [9](#page-11-1) presents the different detectors used for alignment and baseline measurements.
- Figure [10](#page-12-0) demonstrates how speckle patterns vary with different laser configurations.
- Figure [11](#page-12-1) shows the final experimental setup with the piezo disc.
- Figure [12](#page-13-0) documents the various laser configurations developed during this work.
- Figure [13](#page-13-1) visualises the speckle pattern for each laser configuration used.

<span id="page-11-0"></span>![](_page_11_Figure_0.jpeg)

Figure 8. Speckle pattern visualised by RPI Cam HQ (from Setup in Figure [7\)](#page-10-0)

<span id="page-11-1"></span>![](_page_11_Figure_2.jpeg)

Figure 9. The Raspberry Pi No-IR (top left) was used to align invisible IR lasers, the Raspberry Pi HQ camera for showing speckle patterns and the (masked) Thorlabs detector for establishing a photocurrent baseline for our amplifier.

<span id="page-12-0"></span>![](_page_12_Figure_0.jpeg)

Figure 10. Visualization of speckle patterns under different 1 mW IR laser configurations using the square laser array from Figure [12.](#page-13-0) Top left: 1 laser. Bottom right: 10 lasers.

<span id="page-12-1"></span>![](_page_12_Picture_2.jpeg)

Figure 11. Photo of the experimental configuration with the piezo disc.

<span id="page-13-0"></span>![](_page_13_Figure_0.jpeg)

Figure 12. The different laser setups used from left to right: Red laser for initial emulation experiments, Realsense 415 dot projector with iris, reverse engineered Realsense dot projector and driver circuit, discrete circular and square IR laser arrays.

<span id="page-13-1"></span>![](_page_13_Figure_2.jpeg)

Figure 13. Laser configuration and resulting speckle patterns on the camera sensor. Bottom right shows the PSD of the 1d signal. When the Realsense is used, we see a peak at 900 Hz due to the pulsing nature of the dot projector. Note that our detector can only pick up the Realsense speckle pattern if and only if the surface has high reflectivity and is aligned perfectly. The square grid lasers are somewhat distorted, due to mechanical stress on the low grade plastic collimating lenses used.

![](_page_14_Picture_0.jpeg)

Figure 14. Our dot project vs the Realsense camera. The pattern seams different, but this is due to the Realsense using 2 side by side dot projectors. If we cover up one, we get an identical pattern.