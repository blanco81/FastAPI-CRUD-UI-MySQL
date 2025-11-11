import reflex as rx
from app.services.api_service import ApiServiceState
from typing import TypedDict


class LogEntry(TypedDict):
    id: str
    timestamp: str
    user_email: str
    action: str
    details: str


class LogState(ApiServiceState):
    logs: list[LogEntry] = []
    search_query: str = ""
    current_page: int = 1
    items_per_page: int = 20
    total_items: int = 0

    @rx.var
    def total_pages(self) -> int:
        return (self.total_items + self.items_per_page - 1) // self.items_per_page

    @rx.var
    def paginated_logs(self) -> list[LogEntry]:
        return self.logs

    @rx.event
    async def load_logs(self):
        params = {
            "skip": (self.current_page - 1) * self.items_per_page,
            "limit": self.items_per_page,
            "search": self.search_query,
        }
        response = await self.api_get("/logs", params=params)
        if response:
            self.logs = response.get("items", [])
            self.total_items = response.get("total", 0)

    @rx.event
    def set_search_query(self, query: str):
        self.search_query = query
        self.current_page = 1
        return LogState.load_logs

    @rx.event
    def next_page(self):
        if self.current_page < self.total_pages:
            self.current_page += 1
            return LogState.load_logs

    @rx.event
    def prev_page(self):
        if self.current_page > 1:
            self.current_page -= 1
            return LogState.load_logs