SHELL := /bin/bash
.SHELLFLAGS := -eu -o pipefail -c
.PHONY: doctor bootstrap setup dev dev-core dev-messaging dev-ai dev-analytics dev-observability dev-full stop build build-web build-backend build-mobile lint format format-check typecheck test test-unit test-integration test-contracts test-security test-tenancy test-performance check-architecture check-file-length check-function-length check-health check-proto check-workflows check-dependencies check-secrets generate-contracts generate-sdks migrate validate bazel-version bazel-mod-graph

bazel-version:
	./tools/bazel version
bazel-mod-graph:
	./tools/bazel mod graph

doctor:
	@bash scripts/development/doctor.sh
bootstrap:
	bash scripts/bootstrap/bootstrap.sh
setup: doctor bootstrap

dev: dev-core
dev-core:
	docker compose --profile core up -d
dev-messaging:
	docker compose --profile core --profile messaging up -d
dev-ai:
	docker compose --profile core --profile ai up -d
dev-analytics:
	docker compose --profile core --profile analytics up -d
dev-observability:
	docker compose --profile observability up -d
dev-full:
	docker compose --profile full up -d
stop:
	docker compose --profile core --profile messaging --profile ai --profile analytics --profile identity --profile integration --profile observability --profile full down

build: build-web build-backend
build-web:
	pnpm --recursive --if-present build
build-backend:
	for d in services/controlPlane services/coreApi services/identity services/billing services/messaging services/webhookGateway services/automation services/aiGateway services/notifications services/voiceEngine; do (cd $$d && go build ./...); done
	cd services/mediaEngine && cargo build --locked
	for d in services/aiRuntime services/knowledgeEngine services/analytics; do uv build --directory $$d; done
	cd services/realtime && mix compile
build-mobile:
	@bash scripts/development/build-mobile.sh

lint:
	pnpm lint
	for d in services/aiRuntime services/knowledgeEngine services/analytics; do uv run --directory $$d --group dev ruff check src tests; done
	for d in services/controlPlane services/coreApi services/identity services/billing services/messaging services/webhookGateway services/automation services/aiGateway services/notifications services/voiceEngine; do (cd $$d && go vet ./...); done
	cd services/mediaEngine && cargo clippy --all-targets -- -D warnings
	cd services/realtime && mix credo
format:
	find services -name '*.go' -print0 | xargs -0 gofmt -w
	cd services/mediaEngine && cargo fmt
	for d in services/aiRuntime services/knowledgeEngine services/analytics; do uv run --directory $$d --group dev ruff format src tests; done
	cd services/realtime && mix format
	cd packages/contracts && ../../tools/buf format -w
	pnpm format
format-check:
	find services -name '*.go' -print0 | xargs -0 gofmt -d
	cd services/mediaEngine && cargo fmt --check
	for d in services/aiRuntime services/knowledgeEngine services/analytics; do uv run --directory $$d --group dev ruff format --check src tests; done
	cd services/realtime && mix format --check-formatted
	cd packages/contracts && ../../tools/buf format -d --exit-code
	pnpm format:check
typecheck:
	pnpm typecheck
	for d in services/aiRuntime services/knowledgeEngine services/analytics; do uv run --directory $$d --group dev pyright src; done
test: test-unit
test-unit:
	for d in services/controlPlane services/coreApi services/identity services/billing services/messaging services/webhookGateway services/automation services/aiGateway services/notifications services/voiceEngine; do (cd $$d && go test ./...); done
	for d in services/aiRuntime services/knowledgeEngine services/analytics; do uv run --directory $$d --group dev pytest; done
	cd services/mediaEngine && cargo test --locked
	cd services/realtime && mix test
	pnpm test
test-integration:
	python3 -m unittest discover -s tests/integration -p 'test_*.py'
test-contracts:
	python3 scripts/validation/checkContracts.py
test-security:
	python3 scripts/validation/checkSecrets.py
test-tenancy:
	python3 -m unittest discover -s tests/tenancy -p 'test_*.py'
	python3 scripts/validation/checkTenantBoundaries.py
test-performance:
	docker run --rm --network host -e CRM_BASE_URL=$${CRM_BASE_URL:-http://localhost:8080} -v "$$(pwd)/tests/performance:/scripts:ro" grafana/k6:1.2.0 run /scripts/service-smoke.js
check-architecture:
	python3 scripts/validation/checkArchitecture.py
	python3 -m unittest discover -s tests/architecture -p 'test_*.py'
	python3 scripts/validation/checkFolderStructure.py
check-file-length:
	python3 scripts/validation/checkFileLength.py
check-function-length:
	python3 scripts/validation/checkFunctionLength.py
check-health:
	python3 scripts/validation/checkHealthEndpoints.py
check-proto:
	cd packages/contracts && ../../tools/buf format -d --exit-code && ../../tools/buf lint
check-workflows:
	go run github.com/rhysd/actionlint/cmd/actionlint@v1.7.7
check-dependencies:
	python3 scripts/validation/checkFileNames.py
	python3 scripts/validation/checkGeneratedFiles.py
	python3 scripts/validation/checkDependencies.py
	python3 scripts/validation/checkConfiguration.py
	python3 scripts/validation/checkDocumentation.py
check-secrets:
	python3 scripts/validation/checkSecrets.py
generate-contracts:
	pnpm exec openapi-typescript packages/contracts/openapi/health.yaml -o packages/sdkTypeScript/src/health.ts
generate-sdks: generate-contracts
migrate:
	cd services/coreApi && atlas migrate apply --env local
validate: format-check lint typecheck check-architecture check-file-length check-function-length check-health check-proto check-workflows check-dependencies check-secrets test-contracts test-tenancy test-unit
