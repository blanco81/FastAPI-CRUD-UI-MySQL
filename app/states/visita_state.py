import reflex as rx
import logging
from typing import TypedDict
from app.services.api_service import ApiServiceState
from app.states.recluso_state import ReclusoState, Recluso


class Visita(TypedDict):
    id: str
    nome_visitante: str
    identificacao_visitante: str
    telefone_visitante: str
    localizacao_visitante: str
    data_visita: str
    recluso_id: str
    recluso_nome: str
    instituicao_nome: str


class VisitaState(ApiServiceState):
    visitas: list[Visita] = []
    reclusos: list[Recluso] = []
    search_query: str = ""
    current_page: int = 1
    items_per_page: int = 10
    total_items: int = 0
    is_form_open: bool = False
    editing_id: str | None = None
    form_error: str = ""
    form_nome_visitante: str = ""
    form_identificacao_visitante: str = ""
    form_telefone_visitante: str = ""
    form_localizacao_visitante: str = ""
    form_data_visita: str = ""
    form_recluso_id: str = ""

    @rx.var
    def total_pages(self) -> int:
        return (self.total_items + self.items_per_page - 1) // self.items_per_page

    @rx.var
    def paginated_visitas(self) -> list[Visita]:
        return self.visitas

    def _reset_form(self):
        self.editing_id = None
        self.form_error = ""
        self.form_nome_visitante = ""
        self.form_identificacao_visitante = ""
        self.form_telefone_visitante = ""
        self.form_localizacao_visitante = ""
        self.form_data_visita = ""
        self.form_recluso_id = self.reclusos[0]["id"] if self.reclusos else ""

    @rx.event
    def open_new_form(self):
        self._reset_form()
        self.is_form_open = True

    @rx.event
    def open_edit_form(self, visita_id: str):
        self._reset_form()
        visita = next((v for v in self.visitas if v["id"] == visita_id), None)
        if visita:
            self.editing_id = visita["id"]
            self.form_nome_visitante = visita["nome_visitante"]
            self.form_identificacao_visitante = visita["identificacao_visitante"]
            self.form_telefone_visitante = visita["telefone_visitante"]
            self.form_localizacao_visitante = visita["localizacao_visitante"]
            self.form_data_visita = visita["data_visita"]
            self.form_recluso_id = visita["recluso_id"]
            self.is_form_open = True

    @rx.event
    def toggle_form(self, is_open: bool):
        self.is_form_open = is_open
        if not is_open:
            self._reset_form()

    @rx.event
    async def load_visitas(self):
        recluso_state = await self.get_state(ReclusoState)
        await recluso_state.load_reclusos()
        self.reclusos = recluso_state.reclusos
        if self.reclusos and (not self.form_recluso_id):
            self.form_recluso_id = self.reclusos[0]["id"]
        params = {
            "skip": (self.current_page - 1) * self.items_per_page,
            "limit": self.items_per_page,
            "search": self.search_query,
        }
        response = await self.api_get("/visitas", params=params)
        if response:
            self.visitas = response.get("items", [])
            self.total_items = response.get("total", 0)

    @rx.event
    async def submit_form(self, form_data: dict):
        self.form_error = ""
        required_fields = [
            self.form_recluso_id,
            self.form_data_visita,
            self.form_nome_visitante,
            self.form_identificacao_visitante,
        ]
        if not all(required_fields):
            self.form_error = (
                "Recluso, Data, Nome e Documento do visitante são obrigatórios."
            )
            return
        visita_data = {
            "nome_visitante": self.form_nome_visitante,
            "identificacao_visitante": self.form_identificacao_visitante,
            "telefone_visitante": self.form_telefone_visitante,
            "localizacao_visitante": self.form_localizacao_visitante,
            "data_visita": self.form_data_visita,
            "recluso_id": self.form_recluso_id,
        }
        if self.editing_id:
            response = await self.api_put(f"/visitas/{self.editing_id}", visita_data)
        else:
            response = await self.api_post("/visitas", visita_data)
        if response:
            self.is_form_open = False
            self._reset_form()
            yield VisitaState.load_visitas
            yield rx.toast.success("Visita salva com sucesso!")
        else:
            self.form_error = "Ocorreu um erro ao salvar a visita."

    @rx.event
    async def delete_visita(self, visita_id: str):
        deleted = await self.api_delete(f"/visitas/{visita_id}")
        if deleted:
            yield VisitaState.load_visitas
            yield rx.toast.error("Visita removida.")

    @rx.event
    def set_search_query(self, query: str):
        self.search_query = query
        self.current_page = 1
        return VisitaState.load_visitas

    @rx.event
    def next_page(self):
        if self.current_page < self.total_pages:
            self.current_page += 1
            return VisitaState.load_visitas

    @rx.event
    def prev_page(self):
        if self.current_page > 1:
            self.current_page -= 1
            return VisitaState.load_visitas