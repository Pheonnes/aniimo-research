# Facility Personality Efficiency Mapping

This reference separates personality bonuses from Homeland work-ability eligibility.

- [Structured facility mapping](../../../data/homeland/facilities/facility-personality-efficiency-mapping.json)
- [JSON Schema](../../../schemas/homeland-facility-personality-efficiency-mapping.schema.json)
- [AniimoVerse Homeland staffing guide](https://www.aniimoverse.com/guides/homeland-staffing)
- [AniimoTools station reference](https://aniimotools.dev/systems/homeland/stations/)

## Rule

A matching personality letter adds **+20% work efficiency once** at a facility carrying that letter. It does not replace the required work ability or level, and it is not a 20% item-yield bonus. Calculate the conditional time as `base_time / 1.20`; the resulting time is 83.333...% of the unmodified time, not 80%.

## Facility mapping

| Personality | Facilities |
| --- | --- |
| Energetic (E) | Bouncy Brew Keg; Woodworking Bench |
| Instinctive (I) | Dewy House; Phonolfactory Table |
| Practical (S) | Claw Game Cooker; Chimney Kiln |
| Nimble (N) | Floral Windmill; Jukebox Dryer; Blazing Stove |
| Tenacious (T) | Carousel Mill; Simmering Pot |
| Faithful (F) | Joy Wheel Loom; Well; Starfall Hammock |
| Judicious (J) | Crafting Table; Tidewhisper Sandcastle; Nimbus Bed |
| Playful (P) | Mine; Pickling Jar |

These are 19 facility types. Farmland, Woodland, Aniipod Maker, Dance Pad Polisher, Crackle Generator, Heat Furnace, Cooling Unit and Sunlamp have no personality bonus in the captured mapping.

## Form-level limitation

The mapping says which letter benefits each facility; it does not tell us which four letters an individual Aniimo form has. The 225-form identity catalogue and 261-profile Homeland work crosswalk currently do not supply per-form personality values. Every individual match therefore remains unknown until a source-backed per-form personality capture is added.

## Source status

AniimoVerse's staffing guide states that the personality letter adds 20% work efficiency once and does not replace the required ability. AniimoTools' station reference lists the 19 station mappings and notes its in-game check date of 27 November 2026. These are maintained secondary sources, not direct current-client captures by this project.
