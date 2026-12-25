---
id: two-oxygen-glows
name: Two oxygen glows near a white dwarf and V1084 Her
short_description: DESI spectra show faint oxygen light about 10 arcmin across near a hot white dwarf and about 40 near V1084 Her.
claim: Both patches of sky show the two lines of doubly ionised oxygen across many sightlines. The source of the light in each field is open.
claim_type: measurement
status: candidate
kind: emission-nebula
batch_count: 2
moving: false
discoverer: Craig Vander Galien (@CraigVG)
discovered_date: '2026-12-24'
viewer: figure
images:
  cutout: null
  fov_arcsec: 1200
  survey: dss2
  figure: findings/assets/two-oxygen-glows/a.webp
  figure_caption: The gold star marks WDJ204448.75-025613.67. Each dot on the left is a DESI fibre. Dark blue marks the strongest oxygen light. The lines on the right share a fitted velocity. Freeing their velocities gives consistent results.
coords:
  ra_deg: 311.203129
  dec_deg: -2.937149
identifiers:
- WDJ204448.75-025613.67
- Gaia DR3 4224989806164395392
- V1084 Her
- RX J1643.7+3402
- Gaia DR3 1326482511724121344
- V1084 Her (250.940406°, +34.044265°)
reproduce:
  command: python3 findings/code/two-oxygen-glows/rebuild.py
  files:
  - path: findings/code/two-oxygen-glows/rebuild.py
    label: Refit the lines and draw the figures
  - path: findings/code/two-oxygen-glows/spectra.csv
    label: Two lines in each combined spectrum
  - path: findings/code/two-oxygen-glows/fibres.csv
    label: Individual DESI measurements
  - path: findings/code/two-oxygen-glows/tiles.csv
    label: DESI observation identifiers
  - path: findings/code/two-oxygen-glows/epochs.csv
    label: Earth motion for the two visits
  - path: findings/code/two-oxygen-glows/controls.csv
    label: Comparison positions around the white dwarf
  - path: findings/code/two-oxygen-glows/photometry.csv
    label: Annular brightness measurements
  - path: findings/code/two-oxygen-glows/README.md
    label: Methods and full DESI DR1 acknowledgement
  data_inputs: DESI DR1 optical spectra and scalar measurements from NSNS DR0.2. Gaia DR3 positions and GALEX ultraviolet photometry identify the stars.
credit:
  observed_by: DESI Collaboration, Stefan Ziegenbalg (NSNS), ESA/Gaia/DPAC and NASA GALEX
  measured_by: Craig Vander Galien with AI assistance
  found_by: Craig Vander Galien (@CraigVG)
data:
  survey: DESI, NSNS, Gaia, GALEX
  release: DESI DR1, NSNS DR0.2, Gaia DR3, GALEX AIS
  usage_rules: DESI DR1 is CC BY 4.0. Both figures use DESI measurements. NSNS images are CC BY-NC-SA 4.0 and are not reproduced. Full credits in the README.
known_check:
  date: '2026-12-25'
  sources: [Skydex, SIMBAD, VizieR, HASH V/163, planetarynebulae.net, simg.de, arXiv, DataCite, DESI, SDSS, Gaia]
  result: >-
    No earlier report of either oxygen glow was identified at these positions or under these names.
    Neither star was among the named spectroscopic tests in Josh Ludan’s two Skydex reports of 23 December.
    The live HASH list requires login. Its contents, private lists, the unnamed stars in the earlier image screen
    and the rate-limited arXiv API recheck remain UNKNOWN. The relevant individual papers were checked directly.
reported_to: No submission.
---

## Evidence

A patch of glowing oxygen spans about **10 arcmin near a hot white dwarf**. A second, fainter glow near **V1084 Her** spans about **40 arcmin**. In each field, light from the gas appears in spectra taken through many different fibres. Even the fibres aimed at blank sky pick it up.

**A · WDJ204448.75-025613.67** (311.203129°, −2.937149°, ICRS). The light is uneven. Within 6′ its brightness-weighted centre falls 0.85′ west of the white dwarf, with a formal error of 0.28′. The result moves when the area measured changes. In a ring 4–6′ from the star the stronger oxygen line (0.275 ± 0.065 R) is brighter than in 200 heavily overlapping comparison draws from the nearby northwestern tile-overlap patch (covering only a few independent 6′-radius circles, with median −0.05 R and maximum 0.17 R). The weaker line alone is inconclusive that far out.

![Individual DESI fibres around the white dwarf and two oxygen peaks](assets/two-oxygen-glows/a.webp)

**B · V1084 Her** (250.940406°, +34.044265°, ICRS). The brightest part lies south of the variable, with fainter emission extending north. The nearby 6th-magnitude star HR 6222 (1.3′ away) can explain the bright core in narrow-band images. Both oxygen lines remain in DESI spectra even after excluding the inner 10′ around HR 6222.

![DESI fibres averaged in five-arcminute squares around V1084 Her and both oxygen peaks](assets/two-oxygen-glows/b.webp)

Gold stars mark the two objects. North is up and east is left. Each map has its own brightness scale. Darker blue means more oxygen light. The spectra show the two lines of doubly ionised oxygen, called [O III].

## Measured

The table gives the excess over the local background in 5007-equivalent Rayleighs (R), a unit of surface brightness. Velocities refer to the centre of mass of the solar system. Errors are formal 1σ estimates.

| Field and radius | Spectra | 5007 Å (R) | 4959 Å (R) | Velocity (km/s) |
|---|---:|---:|---:|---:|
| A within 3′ | 24 | 1.092 ± 0.102 | 0.326 ± 0.083 | −29.5 ± 3.4 |
| B within 16′ | 1,930 | 0.177 ± 0.010 | 0.068 ± 0.009 | −27.8 ± 2.4 |

In the original 2′ search area in A, the fitted oxygen lines moved by 50.8 ± 6.4 km/s at the telescope between June (3 spectra) and October 2021 (2 spectra on different sightlines). After correcting for Earth's motion the difference was only 2.1 ± 6.4 km/s. A line from the atmosphere would be hard to reconcile with that shift.

Stefan Ziegenbalg’s [Northern Sky Narrowband Survey](https://www.simg.de/nebulae3/dr0_2/index.html) provides an independent check. In A the median oxygen excess falls from about 0.90 R at 1.5–3′ to 0.21 R at 4.5–6′. In B the excess 6–12′ from HR 6222 is 0.159 R. Around 20 comparison stars of similar brightness and colour, the median is 0.000 R and the largest value is 0.110 R. The central halo itself is unremarkable among those stars.

## Inferred

**The origin of A is open.** The hot white dwarf may have shed an old planetary nebula, may be lighting interstellar gas it is passing through, or may be unrelated along the line of sight. [Swan et al.](https://arxiv.org/abs/2609.04314) classify the star as DAO and [Amorim et al.](https://arxiv.org/abs/2607.00430) as DA; hydrogen and ionised helium absorption in its DESI spectrum favour DAO. The temperature is poorly constrained. A narrow Hα emission core seen in the star's spectrum could [come from its own atmosphere](https://arxiv.org/abs/2307.03721) rather than surrounding gas.

**The origin of B is also open: gas lit by V1084 Her, an old shell, or unrelated interstellar gas.** [Mickaelian et al., Fig. 7](https://arxiv.org/pdf/astro-ph/0108377) measured −28 ± 9 km/s from hydrogen light in the binary (Hβ, heliocentric). This agrees with the oxygen velocity, but the hydrogen line may trace moving gas within the system. [Sahman and Dhillon](https://arxiv.org/abs/2112.06629) found no shell in hydrogen light, though the centre of their image was saturated. [Bond et al.](https://arxiv.org/abs/2505.02760) discuss other cataclysmic variables with nearby glowing gas.

## Confidence

Both are candidates. The two lines support real oxygen emission. Either star could be unrelated. The widths are estimates from rings around the stars, with no clear outer edge. Uneven sampling, calibration and the choice of background add uncertainty. The comparison positions test A locally and cannot give a false-alarm rate for the full search.

## Left out

The B measurements exclude bright-time spectra because absorption in other stars can distort the weaker oxygen line. The images here use only DESI data. Josh Ludan reported [five other fields](https://skydex.org/five-hot-stars-oxygen-glows) and [V2162 Cyg](https://skydex.org/v2162-cyg-oxygen-glow) using the same imaging survey. Some screened stars remain unidentified, so priority is open.

## Open questions

Deep imaging could show whether either glow has a rim. These are suggested starting exposures under dark skies. Measuring expansion would take further spectroscopy.

* **A** · Cover at least 25′ × 25′ for 6–10 hours through a 3–5 nm [O III] filter. Add Hα and continuum frames to check for a rim.
* **B** · Cover at least 1° × 1° for 15–25 hours through a 3–5 nm [O III] filter. Add continuum and Hα, mask HR 6222 and repeat at a different camera angle to test scattered light.

## Reproduce

The [script](code/two-oxygen-glows/rebuild.py) refits the [spectra](code/two-oxygen-glows/spectra.csv), combines the [fibre measurements](code/two-oxygen-glows/fibres.csv) and checks the [imaging contrasts](code/two-oxygen-glows/photometry.csv). The [methods and full DESI acknowledgement](code/two-oxygen-glows/README.md) give the inputs and limits.

[DESI Collaboration, DR1](https://ui.adsabs.harvard.edu/abs/2026AJ....171..285D/abstract) under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Independent photometry from Stefan Ziegenbalg’s NSNS DR0.2. Stellar positions from ESA/Gaia/DPAC and ultraviolet data from NASA GALEX via MAST.

## AI disclosure

OpenAI Codex found and measured the candidates. Google Gemini reviewed them with separate code. Claude organised the work. Craig Vander Galien is responsible.
