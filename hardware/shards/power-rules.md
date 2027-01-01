# Power rules for shards

Approved 2027-01-01. Check these for every new shard, before routing its board.

| | Full slot | Small slot |
|---|---|---|
| The most a shard may draw, ever | **382 mA** | **219 mA** |
| Usual cut-off of the slot's switch | 425 mA | 250 mA |
| Draw until the watch starts the shard | **below 100 mA** | **below 100 mA** |

All shards together get at most 800 mA.

- **Why 382 and 219, and not 425 and 250:** the switch's cut-off varies from part to part. These are the lowest values, so a shard that
  stays below them works in every watch.
- **Why 100 mA at first:** the watch must power a shard to read its ID. It reserves 100 mA for that, and the shard's own maximum only
  after reading it. So lights, radios, antennas and boosters must be off at power-up, by hardware and not by firmware.
- **The ID states the maximum** in mA. The watch refuses a shard that states more than its slot delivers, or more than is left of the
  800 mA. A card without an ID counts as 425 or 250 mA, an SD card as 200 mA.

## Shards so far (calculated, not measured)
| Shard | Before the watch starts it | Maximum |
|---|---|---|
| `text-badge` | lights off, a few mA | 166 mA |
| `oled-pair` | displays off, a few mA | about 70 mA |
| `rfid` | about 50 mA, antennas off | about 225 mA |

The firmware keeps these rules in `firmware/slot-logic/` (`slot.rs`, `budget.rs`, `slots.rs`). Change them there and here together.
