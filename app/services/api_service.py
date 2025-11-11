import reflex as rx
import httpx
from typing import Any
from app.config import config
import logging


class ApiServiceState(rx.State):
    token: str | None = rx.LocalStorage(name="auth_token")

    async def _get_headers(self) -> dict:
        headers = {"Content-Type": "application/json"}
        if self.token:
            headers["Authorization"] = f"Bearer {self.token}"
        return headers

    async def _handle_response_errors(self, response: httpx.Response):
        if response.status_code == 401:
            logging.error("Authentication error: Unauthorized")
            self.token = None
            return rx.redirect("/")
        if not 200 <= response.status_code < 300:
            logging.error(f"API Error: {response.status_code} - {response.text}")
            return rx.toast.error(f"API Error: {response.status_code}")

    @rx.event
    async def api_get(self, endpoint: str, params: dict | None = None) -> Any:
        try:
            headers = await self._get_headers()
            async with httpx.AsyncClient() as client:
                response = await client.get(
                    f"{config.API_URL}{endpoint}", headers=headers, params=params
                )
            await self._handle_response_errors(response)
            return response.json() if response.status_code == 200 else None
        except Exception as e:
            logging.exception(f"GET request failed: {e}")
            return rx.toast.error("An unexpected error occurred.")

    @rx.event
    async def api_post(self, endpoint: str, data: dict) -> Any:
        try:
            headers = await self._get_headers()
            async with httpx.AsyncClient() as client:
                response = await client.post(
                    f"{config.API_URL}{endpoint}", json=data, headers=headers
                )
            await self._handle_response_errors(response)
            return response.json() if response.status_code < 300 else None
        except Exception as e:
            logging.exception(f"POST request failed: {e}")
            return rx.toast.error("An unexpected error occurred.")

    @rx.event
    async def api_put(self, endpoint: str, data: dict) -> Any:
        try:
            headers = await self._get_headers()
            async with httpx.AsyncClient() as client:
                response = await client.put(
                    f"{config.API_URL}{endpoint}", json=data, headers=headers
                )
            await self._handle_response_errors(response)
            return response.json() if response.status_code < 300 else None
        except Exception as e:
            logging.exception(f"PUT request failed: {e}")
            return rx.toast.error("An unexpected error occurred.")

    @rx.event
    async def api_delete(self, endpoint: str) -> bool:
        try:
            headers = await self._get_headers()
            async with httpx.AsyncClient() as client:
                response = await client.delete(
                    f"{config.API_URL}{endpoint}", headers=headers
                )
            await self._handle_response_errors(response)
            return response.status_code == 204
        except Exception as e:
            logging.exception(f"DELETE request failed: {e}")
            rx.toast.error("An unexpected error occurred.")
            return False