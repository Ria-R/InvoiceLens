"""
FastAPI application for the InvoiceLens Environment.

Endpoints:
    - POST /reset: Reset the environment
    - POST /step: Execute an action
    - GET /state: Get current environment state
    - GET /schema: Get action/observation schemas
    - WS /ws: WebSocket endpoint for persistent sessions
"""

try:
    from openenv.core.env_server.http_server import create_app
except Exception as e:
    raise ImportError(
        "openenv is required. Install with: uv sync"
    ) from e

try:
    from ..models import InvoiceLensAction, InvoiceLensObservation
    from .invoice_lens_environment import InvoiceLensEnvironment
except (ImportError, ModuleNotFoundError):
    from models import InvoiceLensAction, InvoiceLensObservation
    from server.invoice_lens_environment import InvoiceLensEnvironment


app = create_app(
    InvoiceLensEnvironment,
    InvoiceLensAction,
    InvoiceLensObservation,
    env_name="invoice_lens",
    max_concurrent_envs=1,
)


def main(host: str = "0.0.0.0", port: int = 8000):
    """Entry point for uv run server."""
    import uvicorn
    uvicorn.run(app, host=host, port=port)


if __name__ == "__main__":
    main()
