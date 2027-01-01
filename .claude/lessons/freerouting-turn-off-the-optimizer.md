Run Freerouting 2.6 with `--router.optimizer.enabled=false`, because the optimizer can hang after routing is already complete and no result gets written.

- Seen on the five-slot board: routing finished in 101 s, the optimizer stalled, and the time limit killed the run before the `.ses` file was saved.
- Also pass `--router.autorouter.via_in_pad=false`. It defaults to true when the board allows it, and open vias in pads steal solder during assembly.
- `via_in_pad=false` is not enough on its own. The separate fanout stage ignores it, so also pass `--router.fanout.enabled=false` and
  `--router.autorouter.via_touching_pad=false`. Without them the RFID shard got 57 to 120 vias in pads, and KiCad's rule check says nothing.
- Vias can also land in a card's gold contacts. Forbid vias there with a rule area, and check via positions against pads afterwards.
- In KiCad set inner planes to layer type "power" before exporting, or signals get routed through the ground plane.
- `--router.autorouter.item_order_seed=N` gives different results; several seeds side by side beat more passes.
