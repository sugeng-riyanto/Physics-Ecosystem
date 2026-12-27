# R4 Scientifically Accurate Edition — cover audit
27 December 2026 · Physics Ecosystem · Student books 9702 and 0893

## Object-by-object checks
| Cover | Objects reviewed and corrections |
|---|---|
| 9702 front | Light source, prism, screen and optical bench depicted inactive, eliminating fictitious rays. Independent vector prism ray trace computed using Snell's law. Vernier caliper shown as an instrument rather than a fabricated reading. Three-blade horizontal-axis wind turbines, rooftop photovoltaic panels, bridge, transport and water reflections retained as plausible illustrative technologies. |
| 9702 back | Mangrove trees, tidal water, stilt dwellings, empty boat and sunset illumination. Removed decorative wave traces that implied physical propagation without defined conditions. No identifiable human figure. |
| 0893 front | Removed oversized floating Earth and satellite (misleading scale); globe on bench is an educational model. Telescope points above horizon away from the Sun, microscope has eyepieces, objectives and stage, glassware and plant specimens shown without unsupported numerical readings. Greenhouse photovoltaic modules, rainwater tank, wetland, mountain and vegetation depict integrated scientific systems. Water molecule rendered as ball-and-stick model, not scale. |
| 0893 back | Replaced reef coral imagery with mangrove root habitat, muddy sediment, juvenile fish, crab, shorebird, wetland observation hut and monitoring platform. No human figures. |

## Numerical validation and visual workflow
- Prism: 60° apex, incidence 50° to normal, air n≈1. For each wavelength, r1=asin(sin(i)/n), r2=60°−r1, e=asin(n sin(r2)), deviation=i+e−60°. Flint glass illustrative indices: red 1.662, green 1.674, violet 1.698. Calculated deviation 53.419°, 54.959°, 58.332° respectively; no total internal reflection for these inputs. Red deviates least, violet most. Schematic, not a measured experiment; other intermediate wavelengths omitted for clarity.
- H₂O: two equal bond vectors separated by 104.5° (numerical assertion), orthographic Cycles render with physically based rough materials, neutral ambient/key/fill/rim illumination, conventional oxygen red/hydrogen white. Vector angle arc and labels are placed using the same projected geometry. Model colors and ball radii are representational, not actual atomic colors or sizes.
- Python, NumPy, Pillow and PyMuPDF used for calculations, sRGB linear-light toning, exact overlapping panorama crops, vector overlay and PDF assembly; Blender 4.3.2 Cycles rendered the molecule. Manim installation was attempted but unavailable; it was not used to render these covers.
- Landscape images are generated editorial illustrations, checked visually for lighting direction, plausible reflection, coherent environment and equipment form. They are not calibrated lighting simulations, engineered designs, geographical maps, certified optical instruments or experimental evidence.
- Each title uses one newly generated panoramic source image spanning front and back. Identical overlapping artwork pixels are verified programmatically before PDF assembly. Physics uses navy/cyan sunset engineering; Science uses emerald/turquoise morning ecology, greenhouse and field laboratory. The horizon, shoreline, lighting and water form one continuous visual scene; the back text panel is now a rounded translucent navy card (55% opacity) with a fine partially transparent border; the panorama remains visible behind the text, and the SDG row fills retain contrast. The 9702 scene was shifted upward without distortion to retain the bench and caliper above the footer. No actual geographic location is claimed.
- No human figures, no fabricated equipment readouts. Story text, TOK, integrated science and technology and all 17 SDGs (grouped in five themes) preserved.

## PDF checks
- 9702 master: 370 pages (368 interior pages); 0893 master: 221 pages (219 interior pages). All 587 non-cover pages verified unchanged by extracted-text SHA-256 and raster SHA-256 at 0.4× rendering; original page dimensions and outline/page labels match.
- The separate front-matter and end-matter PDFs used by the flipbooks also preserve all non-cover pages using the same tests. A4, B5, mobile and flat-wrap proofs retain existing text/layout; print proofs maintain original trim/bleed/crop boxes. Mobile proof is vector-backed instead of flattened.
- Original PDFs and prior cover proofs retained in Drive; public branch preserves previous files in Git history. No change to book chapters. Existing public download filenames retained for compatibility, including 0893's legacy v1.0 file name; Drive master is v5.0 with R4 cover revision.

## References
- OpenStax University Physics, Vol. 3, dispersion and refraction: https://assets.openstax.org/oscms-prodcms/media/documents/UniversityPhysicsVolume3-WEB.pdf
- OpenStax Chemistry: molecular structure and polarity: https://openstax.org/books/chemistry-atoms-first-2e/pages/4-6-molecular-structure-and-polarity
- OpenStax College Physics: microscopes: https://openstax.org/books/college-physics-2e/pages/26-4-microscopes
- U.S. Department of Energy: https://www.energy.gov/cmei/systems/how-do-wind-turbines-work and https://www.energy.gov/cmei/systems/solar-photovoltaic-cell-basics
- NOAA: https://oceanservice.noaa.gov/facts/mangroves.html

## Publication format
The GitHub connector limits individual requests to 16 MiB. The verified archived full PDF remains at its existing repository path and a lossless incremental PDF cover update is stored under each flipbook’s r4-master directory. The viewer appends the update bytes to the archived PDF, checks exact byte length and SHA-256, then offers download or preview. The Drive masters are ordinary single PDF files with the exact same byte sequence. The old visual version is retained in the archived base PDF, not visible in the R4 document. The flat wrap PDF is also published next to the viewer.

- Official publisher logo: extracted from the existing title pages of both master PDFs (identical image SHA-256). Original colors, proportions and alpha retained. Front cover lower-right 54 pt, back cover lower-right 35 pt to clear disclaimer.
