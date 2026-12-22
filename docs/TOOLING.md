# Tooling ledger (skills, MCP servers, plugins)

One row per candidate or installed tool. Only the owner approves installs (SRS section 18).

| Date | Name | Type (skill / MCP / plugin) | Source URL + pinned version | License | Why needed | Scripts or network/credential access | Risk | Status (proposed / approved / installed / removed) | Approved by |
|---|---|---|---|---|---|---|---|---|---|
| — | context7 | MCP (remote) | https://mcp.context7.com/mcp | — | current library docs | network, no credentials | low | installed (project config) | owner |
| 2026-12 | agensi | MCP (remote, OAuth) | https://mcp.agensi.io/mcp/auth (as supplied by owner; directory lists /mcp) | per skill | find and load agent skills | loads untrusted skill text; paid skills cost credits; owner signs in | medium; mitigated by TL-07 | approved | owner |
