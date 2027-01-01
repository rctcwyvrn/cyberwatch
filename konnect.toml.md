# konnect.toml

## Function
Points the Konnect MCP server at the running KiCad so it can edit the open board.

## Interface
- `ipc_address`: KiCad's API socket. Read at Konnect start-up from the working directory (the project root).

## Implementation
Changes that need live KiCad, such as `update_pcb_from_schematic`, fail with `not_configured` without this file.

## Assertions
- The socket matches the one KiCad creates (`/tmp/kicad/api.sock`), and KiCad's API server is enabled.
- Start only one KiCad: a second instance uses a different socket name.
