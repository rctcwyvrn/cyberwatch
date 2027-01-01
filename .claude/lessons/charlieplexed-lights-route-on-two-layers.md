A 16 x 9 grid of 0201 lights on an IS31FL3731 routes on two layers without an autorouter if every via sits on the same side of its light.

- Rows on the front, columns on the back, one 0.2 / 0.45 mm via per light. Vias on alternating sides collide where the two halves meet.
- Turn the driver 90 degrees: its CA and CB pins then come out in column order.
- See `hardware/shards/text-badge/routes.py`.
