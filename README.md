# Jini Telemetry Hub

Real-time executive telemetry and KPI synthesis bridge unifying local SQLite ops databases, outbound send logs, API credit probes, and automated 1-page executive briefings.

## Components

- **`jini_telemetry_engine.py`**: Live connector aggregating SQLite databases, outbound logs, lead queue counts, and external API health checks.
- **`jini_telemetry_daemon.py`**: Lightweight background poller keeping dashboard telemetry fresh.
- **`executive_kpi_synthesizer.py`**: Zero-fabrication 1-page markdown executive KPI brief generator.

## Quickstart

```bash
python3 executive_kpi_synthesizer.py --config config.example.json
```

## License

MIT © Salehin Ahmed Polin

## Configuration

API keys are read from environment variables only. Copy `.env.example` to `.env` and fill in your own keys.
The agent roster, efficiency and task-count values in the dashboard payload are demo placeholders, not measured metrics.
