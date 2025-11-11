import reflex as rx
from app.services.api_service import ApiServiceState


class DashboardState(ApiServiceState):
    total_reclusos: int = 0
    total_instituicoes: int = 0
    total_funcionarios: int = 0
    total_visitas: int = 0
    reclusos_por_instituicao: list[dict[str, int | str]] = []
    niveis_seguranca: list[dict[str, int | str]] = []
    regimes_pena: list[dict[str, int | str]] = []

    @rx.event
    async def load_dashboard_data(self):
        response = await self.api_get("/stats/dashboard")
        if response:
            stats = response
            self.total_reclusos = stats.get("total_reclusos", 0)
            self.total_instituicoes = stats.get("total_instituicoes", 0)
            self.total_funcionarios = stats.get("total_funcionarios", 0)
            self.total_visitas = stats.get("total_visitas", 0)
            self.reclusos_por_instituicao = stats.get("reclusos_por_instituicao", [])
            self.niveis_seguranca = stats.get("niveis_seguranca", [])
            self.regimes_pena = stats.get("regimes_pena", [])