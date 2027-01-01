Konnect's Specctra (autorouter) export only handles simple 2-layer boards, so a 4-layer board must be exported and re-imported with KiCad's own Python module.

- Work on a scratch copy: `pcbnew.ExportSpecctraDSN`, run Freerouting, then `pcbnew.ImportSpecctraSES`.
- Freerouting only writes its `.ses` file when it finishes. If a time limit cuts it off, there is no output, even if everything was already routed.
- 0.15 mm clearance with 0.5 mm vias did not finish on this board. 0.13 mm clearance with 0.55/0.3 mm vias did, and it meets KiCad's 0.25 mm hole clearance.
