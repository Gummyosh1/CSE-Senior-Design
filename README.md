# CSE Senior Design Team 1: AV Traffic Simulation for The Hartford

A SUMO traffic simulation of downtown Hartford, Connecticut, built to study how autonomous vehicles (AVs) could change traffic safety and auto insurance. Sponsored by **The Hartford**, CSE 4939W, University of Connecticut, 2026–27.

The scenario mixes 768 human-driven cars (SUMO's Krauss model) with 256 AVs (SUMO's Adaptive Cruise Control model) on a real road network imported from OpenStreetMap. It records trip times, delays, and safety warnings for each group.

![Downtown Hartford in sumo-gui](https://github.com/Gummyosh1/CSE-Senior-Design/wiki/images/hartford-network-sumo-gui.png)

## 📖 Documentation

**Full documentation is in the [project wiki](https://github.com/Gummyosh1/CSE-Senior-Design/wiki):**

- [Getting Started](https://github.com/Gummyosh1/CSE-Senior-Design/wiki/Getting-Started): install SUMO and run the simulation
- [Architecture and Technical Stack](https://github.com/Gummyosh1/CSE-Senior-Design/wiki/Architecture-and-Technical-Stack): how the pieces fit together, with a module and function reference
- [Results](https://github.com/Gummyosh1/CSE-Senior-Design/wiki/Results): what our runs show so far

## Quick start

Requires [SUMO](https://eclipse.dev/sumo/) 1.27 or newer and Python 3.

```bash
cd downtown-hartford
sumo-gui -c osm.sumocfg                  # watch it (AVs are blue, human drivers gray)
sumo -c osm.sumocfg --log run.log        # or run without the GUI and save the log
python3 ../tools/compare_types.py tripinfos.xml osm.passenger.trips.xml run.log
```

## Repository layout

| Path | Contents |
|---|---|
| `downtown-hartford/` | The SUMO scenario: network, traffic demand, vehicle types, configuration, and outputs |
| `tools/` | Python scripts for analyzing runs and changing the share of AVs |
| `docs/` | Map-data notes and write-ups of individual simulation runs |

## Team

Connor · Keaden · Henry · Jo · Nomar

Map data © [OpenStreetMap](https://www.openstreetmap.org/copyright) contributors, available under the Open Database License.
