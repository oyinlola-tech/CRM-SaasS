#!/usr/bin/env bash
set -euo pipefail
pnpm install --frozen-lockfile
go work sync
go install github.com/bufbuild/buf/cmd/buf@v1.75.0
for service in services/aiRuntime services/knowledgeEngine services/analytics; do uv lock --directory "$service"; done
cargo generate-lockfile --manifest-path services/mediaEngine/Cargo.toml
(cd services/realtime && mix deps.get)
