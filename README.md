# Flexible ZnO/CuO solar cells

**Kartik Singh · Materials Engineering · IIT Gandhinagar · September–December 2026**

[Project report](Project_Report.pdf) · [Presentation](Presentation.pdf) · [Plot index](data/plots.csv) · [Source check](data/audit.txt)

I fabricated **12 flexible solar cells** to investigate how changing the number of ZnO and CuO coatings affects the electrical response to white and ultraviolet light. I made three devices per design and kept the carbon electrode at one coat.

| Device structure | Spin coater | Electrical measurements |
|---|---|---|
| <img src="images/device-stack.png" width="330" alt="Layer stack from PET to carbon"> | <img src="images/spin-coater.png" width="150" alt="Spin coater"> | <img src="images/measurement-setup.png" width="150" alt="Electrical instruments"> |

## Fabrication

1. Ground standard ZnO and CuO previously annealed at 300 °C. Dispersed each powder separately in methanol and bath-sonicated for about 30 minutes.
2. Mounted transparent, conductive ITO-coated PET on glass with Kapton tape. Spin-coated n-type ZnO, followed by p-type CuO, drying the films between coats.
3. Applied carbon ink and silver contact dots. Used a source measure unit for current–voltage sweeps and a digital multimeter for voltage–time measurements.

| Design | ZnO coats | CuO coats | Devices made | Example UV voltage trace |
|---|---:|---:|---:|---|
| 1 | 2 | 2 | 3 | [Device 1](graphs/c1-d1-vt-uv.png) |
| 2 | 2 | 3 | 3 | [Device 1](graphs/c2-d1-vt-uv.png) |
| 3 | 3 | 2 | 3 | [Device 1](graphs/c3-d1-vt-uv.png) |
| 4 | 3 | 3 | 3 | [Device 1](graphs/c4-d1-vt-uv.png) |

## What the devices showed

The clearest switching pattern appeared in design 1, device 1 under UV. Voltage rose and fell repeatedly as the light was switched. The presentation reports a stronger response under UV than white light, with substantial variation between devices. Adding coats did not consistently improve the response.

<img src="graphs/c1-d1-vt-uv.png" width="510" alt="Voltage versus time for configuration 1 device 1 under UV">

Some current–voltage curves were nearly linear. These measurements show light sensitivity, but they do not establish power conversion efficiency. A follow-up study would measure illuminated area and incident power under calibrated conditions and repeat the comparison across all devices.

## Evidence and reproducibility

The slides show two devices per design. The [graphs](graphs) preserve the original left and right plots as labelled. **Slide 15, device 1 and slide 26, device 2 use the same image** under different labels. Both entries are flagged and excluded from the plot count below. Original instrument readings are unavailable, so the repository contains no reconstructed measurements or calculated performance averages.

Run `python analysis/audit.py` from the repository root with Python 3. The script checks image contents using SHA-256. It finds 40 plot positions, 39 distinct images and 38 positions after excluding both ambiguous labels. These counts describe available evidence, not device yield.
