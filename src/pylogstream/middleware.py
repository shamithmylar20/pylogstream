"""Framework middleware integrations."""

import uuid
from typing import Optional


class FastAPIMiddleware:
    def __init__(self, app, logger, header_name="X-Correlation-ID"):
        self.app = app
        self.logger = logger
        self.header_name = header_name

    async def __call__(self, scope, receive, send):
        if scope["type"] != "http":
            await self.app(scope, receive, send)
            return

        headers = dict(scope.get("headers", []))
        correlation_id = headers.get(
            self.header_name.lower().encode(),
            str(uuid.uuid4()).encode()
        ).decode()

        async with self.logger.context(correlation_id=correlation_id):
            self.logger.info(
                "request_started",
                method=scope.get("method"),
                path=scope.get("path"),
            )
            await self.app(scope, receive, send)
