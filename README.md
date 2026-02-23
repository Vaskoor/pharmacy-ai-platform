# PharmacyAI — Agentic Online Pharmacy Platform

A production-oriented online pharmacy built on a multi-agent architecture:
autonomous agents handle medicine search, prescription validation, order
processing, compliance screening and customer support over a FastAPI backend
with a React frontend.

## Agent architecture

Agents share an orchestrator contract (`backend/app/agents`): a base class
with tool registration, plus domain agents for medicine search, prescription
validation, order processing, compliance and support. The orchestrator routes
a conversation to the right agent and merges structured results.

## Safety services (this release)

- **Interaction screening** (`backend/app/services/interactions.py`) — a
  curated rule table over common interacting classes, severity-ordered
  findings (contraindicated, major, moderate, minor) with mechanism and
  recommended action; exposed to the prescription-validation agent
- **Refill scheduling** (`backend/app/services/refills.py`) — day-supply
  math, adherence rate, reminder dates and an upcoming-refill horizon
- **Health endpoints** (`backend/app/api/health.py`) — liveness and
  readiness for the compose deployment, reporting the loaded rule count

## Clinical safety

Automated checks are decision support, not medical advice. Interaction
findings are conservative: any major-severity finding blocks automatic
fulfilment and routes to pharmacist review.

## Running

```bash
docker compose up --build
# backend on :8000, frontend on :3000
```

Backend tests:

```bash
cd backend && pytest tests -q
```

## Documentation

See [ARCHITECTURE.md](ARCHITECTURE.md), [TECH_STACK.md](TECH_STACK.md) and
[PROJECT_SUMMARY.md](PROJECT_SUMMARY.md).

## License

MIT — see [LICENSE](LICENSE).
