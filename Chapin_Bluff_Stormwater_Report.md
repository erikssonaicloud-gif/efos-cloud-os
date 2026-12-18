# Chapin Court and Bluff Street \| Stormwater terrain analysis

**Chapin verdict: Category 4 — Standard Street\-Connected Drainage, at the modeled surface\-routing level\.** The terrain supports a streetward outlet and small local depressions\. It does not establish actual collection by the City\. The recorded Lot 27 drainage easement slopes toward Chapin Court along the sampled boundary\. Its existence does not establish an installed pipe or a connection serving Lot 23\.

**Bluff benchmark:** a pronounced depression occupies most of the parcel, within a larger basin extending outside it\. It has a modeled spill route\. Treat Bluff as a depression\-dominated parcel; complete retention in all storms was not tested or established\.

|Measure                                                                                             |12054 Chapin Court        |302 Bluff Street            |
|----------------------------------------------------------------------------------------------------|-------------------------:|---------------------------:|
|Official tax lot                                                                                    |32E06CC00123              |22E31AC12400                |
|Bare-earth range touching parcel (ft NAVD88)                                                        |476.41–482.44             |168.48–170.61               |
|House-centroid ground minus street-centerline ground (ft)                                           |+2.77                     |−1.19                       |
|Backyard proxy minus street-centerline ground (ft)                                                  |+3.42                     |−2.01                       |
|Maximum depression depth on parcel (ft)                                                             |0.40                      |1.61                        |
|Parcel area deeper than 0.1 / 0.5 / 1.0 ft (%)                                                      |4.70 / 0 / 0              |88.18 / 76.81 / 43.87       |
|Static modeled storage inside parcel (ft³; all depressions)                                         |87                        |2,095                       |
|Principal depression, entire basin storage to modeled spill (ft³)                                   |80.5                      |9,022                       |
|Parcel area whose raw routes first encounter any positive-depth local depression / mapped street (%)|55.89 / 44.11             |98.40 / 1.60                |
|Nearest mapped City inlet, boundary distance and ground Δz                                          |31847; 79.4 ft; −2.74 ft  |45529; 30.2 ft; −0.53 ft    |
|First inlet within 1 m along filled-terrain route                                                   |31840, ~478 ft from lot   |45524, ~78 ft from lot      |
|Dominant soil component, HSG, representative surface Ksat                                           |Bornstedt (85%), C, 9 µm/s|Xerochrepts (60%), C, 8 µm/s|

## Reading the terrain

At Chapin, 4\.70% of the parcel is more than 0\.1 ft below a modeled spill surface &#40;\~377 ft²&#41;\. About 279 ft² of that overlaps the mapped building footprint, 98 ft² falls in the side\-yard proxy, and none falls in the front\- or backyard proxies\. The deepest cell is outside the mapped building\. LiDAR interpolates bare earth under a building; these values are especially uncertain as estimates of usable storage\. Small depressions collect contributing flow from surrounding higher ground, so the land feeding a depression can be much larger than the area lying below its spill level\. A modeled first encounter with even a tiny depression cannot establish permanent storage\.

The Chapin street\-to\-Lot 27 profile rises 5\.23 ft overall\. The shared Lot 22/23 boundary drops 3\.65 ft from its Lot 27 end to its street end\. The row of lots 24 → 23 → 22 actually runs westward &#40;\~268°&#41;\. Both that profile and a true north–south profile are included\. Plat Sheet 1, p\. 3, places the Lot 27 private drainage easement on the Lot 22 side and the sanitary sewer lateral easement on the Lot 23 side\. Plotted easement placement uses the GIS boundary and recorded 8\-ft width, not a survey stakeout\.

On the filled surface, 100% of sampled parcel area at Chapin reached the mapped street polygon by Chapin Court and encountered inlet 31840 within the 200 m search buffer\. At Bluff the corresponding inlet was 45524\. The first road there was assigned by nearest centerline at ROW entry and was predominantly 3rd Street\. Halving or doubling the 1 m inlet tolerance did not change the percent encountering an inlet on either site\. The route network and cross\-sections represent possible gravity flow after storage fills\. The 1\-m grid cannot resolve curb openings, downspouts, fences, discrete curb heights or capture efficiency\. A separate run comparing \~218 m and 360 m input buffers found no change in filled elevation at parcel\-center cells for either parcel\.

## Overtopping scenarios for the principal Chapin depression

Modeled floor 479\.35 ft NAVD88; spill surface 479\.75 ft; static storage 80\.5 ft³ &#40;\~602 US gal&#41;\. The filled\-route catchment is about 5,113 ft² including \~2,132 ft² off parcel\. This catchment includes potential inflow after upstream depressions fill\. The storm test below uses only **1,738 ft² of Lot 23** whose modeled raw paths first reach this depression, of which \~957 ft² overlaps mapped roof\. It excludes off\-parcel inflow and later spills from upstream depressions\. No measured roof outlet or ponded infiltration rate was available\.

|24-hour recurrence|City fallback depth (in)|Lot contribution if mapped roof drains here (ft³)|Lot contribution if that roof drains elsewhere (ft³)|
|------------------|-----------------------:|------------------------------------------------:|---------------------------------------------------:|
|2 years           |2.8                     |256–302                                          |51–97                                               |
|10 years          |3.5                     |341–397                                          |81–137                                              |
|25 years          |4.0                     |404–466                                          |104–166                                             |
|100 years         |4.5                     |468–536                                          |128–196                                             |

Ranges are paired cover assumptions, not confidence intervals\. The 2\-year result changes sides of the 80\.5 ft³ storage threshold if roof runoff bypasses the depression\. The lower 10\-year roof\-bypass estimate is 80\.7 ft³, too close to storage for a meaningful overtopping decision\. Even an exceedance only indicates that an initially empty modeled depression could spill under those assumptions\. No storm, ponding or public capture was observed in this run\.

Rainfall comes from the City’s March 2020 Stormwater and Grading Design Standards &#40;Atlas 2, Volume X, City\-wide depths&#41;\. Atlas 14 returned HTTP 200 with a service message that the selected location was outside a project area\. The City’s table was recovered in the municipal meeting packet, PDF p\. 60\. Curve numbers follow USDA NRCS National Engineering Handbook chapter 9, table 9–5\. Use CN 98 for contributing roof and 74 or 86 for the remaining assumed good or poor grass on dominant HSG C, initial abstraction 0\.2S\. Unmeasured driveways and patios, mixed soils, antecedent storage, pipe diversions and infiltration introduce uncertainty\. No extra ponded infiltration was credited\. Whole\-lot and individual\-depression volumes are in the storm CSV\.

## Provenance, limitations and status

**Run status: partial\.** Both official parcel polygons, all three supplied reference PDFs, neighbor polygons, the USGS Portland Metro 2024 native 1\-m bare\-earth mosaic, building outlines, street/pavement layers, City public storm layers and SSURGO records were obtained\. Both sites passed terrain coverage and no\-data checks\. The 2024 LiDAR metadata identify acquisition February 3 to August 9, NAD83 UTM zone 10N, elevations in meters NAVD88\. All grids were sampled on the native 1\-m alignment; reported asset Δz values use bare earth at the asset and nearest parcel\-boundary point\. City surveyed rim or invert attributes can have a different vertical datum\. Site\-specific vertical accuracy, infiltration, exact legal ROW and actual structure capture were not measured\. The City’s “In ROW” polygon is a mapped street\-surface proxy, not a surveyed legal ROW\. Exact survey\-grade curb elevation, driveway extent and field\-verified roof routing remain unresolved\. The two parcels have one intersecting SSURGO map unit each\. The mapped annual minimum water\-table depth for Chapin is 76 cm; the Bluff record has no annual water\-table value\. See the component, horizon, restriction and water\-table CSVs for mixtures and nulls\.

The public API does not provide information on private downspouts, curb weep holes, foundation drains, drywells, soakage trenches, or installed connections to the Lot 27 private drainage line. Verification requires a site inspection or a documented observation of discharge. This analysis did not determine billing or eligibility under the ordinance.
