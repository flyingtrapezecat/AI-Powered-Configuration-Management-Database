# AI-Powered Configuration Management Database

A local-first configuration management database (CMDB) designed to help
IT teams reconcile conflicting inventory data, understand service
dependencies, and investigate the impact of infrastructure outages.

## Problem

IT inventory data is often distributed across multiple systems.
Different sources may disagree about device ownership, application
dependencies, or asset attributes.

These inconsistencies make it difficult to determine which information
is trustworthy and who may be affected when a service fails.

## Planned capabilities

- Import and normalize inventory data from multiple sources.
- Identify duplicate assets and conflicting records.
- Track data provenance and manual corrections.
- Model dependencies between users, devices, and applications.
- Simulate service outages and explain downstream impact.
- Answer natural-language inventory questions using validated,
  read-only query plans.

## Architecture

The project follows a modular monolith architecture with PostgreSQL
as the primary data store.

| Component | Technology |
| --- | --- |
| Backend | Python, FastAPI |
| Database | PostgreSQL |
| Database migrations | Alembic |
| Frontend | React, TypeScript |
| Graph visualization | React Flow |
| Testing | pytest, Playwright |
| Local infrastructure | Docker Compose |

## Development status

Early development. The repository foundation and local development
environment are being established.

Setup instructions will be added once the initial backend is runnable.