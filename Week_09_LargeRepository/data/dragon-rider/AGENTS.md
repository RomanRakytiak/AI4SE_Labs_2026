# DRAGONRIDER Repository Instructions

## Project

DRAGONRIDER is a Java feature-toggle library and application split into Maven modules. The root `pom.xml` aggregates the core library, integrations, storage adapters, web/API modules, and supporting tools. The project targets Java 8; preserve compatibility with that source and target level.

## Working in this repository

- Read the affected module's `pom.xml` and nearby implementation/tests before changing behavior.
- Keep changes within the responsible Maven module; use existing shared modules rather than introducing duplicate implementations or circular dependencies.
- Follow the existing Java package structure and style. Keep production code under `src/main` and tests under `src/test`.
- Add or update focused tests for behavior changes. Preserve existing configuration, persistence mappings, API shapes, and serialized/resource formats unless the task explicitly changes them.
- Manage dependency versions through the existing root POM conventions. Avoid broad dependency or framework upgrades as part of unrelated changes.
- Keep documentation and resource changes aligned with the module they describe; do not rewrite copied license texts or unrelated fixtures.

## Validation

Run the relevant module tests from this repository's root, building required sibling modules as needed (for example, `mvn -pl <module> -am test`). For cross-module changes, run the root Maven test build when practical. Report pre-existing or environment-related failures rather than masking them.
