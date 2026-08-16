import time
import uuid
import logging
from fastapi import Request, Response
from starlette.middleware.base import BaseHTTPMiddleware

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(name)s: %(message)s")
logger = logging.getLogger("rag.middleware")


class RequestContextMiddleware(BaseHTTPMiddleware):
    """
    Middleware to attach unique request ID, trace execution latency,
    and enforce request-level logging.
    """

    async def dispatch(self, request: Request, call_next) -> Response:
        request_id = request.headers.get("X-Request-ID", str(uuid.uuid4()))
        request.state.request_id = request_id
        
        start_time = time.time()
        logger.info(f"Incoming Request: {request.method} {request.url.path} [RequestID: {request_id}]")
        
        response = await call_next(request)
        
        process_time = (time.time() - start_time) * 1000
        response.headers["X-Request-ID"] = request_id
        response.headers["X-Response-Time-MS"] = f"{process_time:.2f}"
        
        logger.info(f"Completed Request: {request.method} {request.url.path} - Status: {response.status_code} in {process_time:.2f}ms")
        return response
