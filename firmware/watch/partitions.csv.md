# partitions.csv

## Function
Divides the 8 MB flash.

## Interface
| Name | Size | For |
|---|---|---|
| `nvs` | 24 KB | Settings and Bluetooth pairings |
| `otadata`, `phy_init` | 8 KB, 4 KB | Which firmware copy runs; radio calibration |
| `ota_0`, `ota_1` | 3 MB each | Two copies of the firmware |
| `storage` | 1.9 MB | Files |

## Implementation
`espflash` writes this table. ESP-IDF's own build does not read it, so its size check uses another table.

## Assertions
- [ ] The last partition ends at 0x800000, the end of the flash.
- [ ] Firmware partitions start at a multiple of 0x10000.
- [ ] Changed only with a plan for watches in use: moving a partition loses its contents.
