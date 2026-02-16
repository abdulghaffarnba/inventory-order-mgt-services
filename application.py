from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from config import ENVIRONMENT

from app.utils.logger import get_logger
from app.routers import products, orders

logger = get_logger(__name__)
application = FastAPI()

application.include_router(products.router)
application.include_router(orders.router)

# Health Checker
@application.get("/health")
async def root():
    return {"message": ENVIRONMENT + " API is working!"}


@application.middleware("http")
async def log_requests(request: Request, call_next):
	logger.info(f"Incoming request | method={request.method} | path={request.url.path}")
	try:
		response = await call_next(request)
		logger.info(f"Response sent | status_code={response.status_code} | path={request.url.path}")
		return response
	except Exception as e:
		logger.error(f"Unhandled error | path={request.url.path} | error={e}")
		return JSONResponse(status_code=500, content={"detail": "Internal Server Error"})