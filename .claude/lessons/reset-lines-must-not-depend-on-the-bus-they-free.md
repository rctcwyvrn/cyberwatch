A reset line that frees a hung bus must come from a pin that works without that bus.

- Assumed: a port expander pin could reset the I2C switch if a shard hung a branch.
- True: a hung branch also blocks the expander, because it sits on the same bus. Found on 2027-01-01, before anything was ordered.
- Next time: for every recovery path, ask whether it still works in the fault it is for. If pins are short, share a reset that is rarely used.
