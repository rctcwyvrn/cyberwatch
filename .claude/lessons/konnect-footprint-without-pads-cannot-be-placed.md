Konnect's `create_footprint` leaves out the reference text when a footprint has no pads, and `place_component` then refuses to place it.

- Give outline-only footprints at least one pad, such as an unplated hole.
- It also draws a silkscreen box and pin-1 dot by default. Delete them on card-edge contacts.
