# link/build.rs

## Function
Generates the Rust messages from `proto/cyberwatch.proto`.

## Interface
Run by Cargo. Needs `protoc`, which comes from `shell.nix`.

## Implementation
Every text and list gets a fixed maximum here, because the definition file cannot hold them. They are repeated there as comments.

## Assertions
- [ ] Every `string`, `bytes` and `repeated` field of the definition has a limit here. Without one the build fails.
- [ ] The limits match the comments in the definition; the app must keep to them too.
