import reflex as rx
import logging
from typing import TypedDict
from app.services.api_service import ApiServiceState
from app.states.recluso_state import ReclusoState, Recluso


class Prontuario(TypedDict):
    id: str
    recluso_id: str
    recluso_nome: str
    tipo_sanguineo: str
    alergias: str
    medicacao_continua: str
    condicoes_previas: str


class ProntuarioState(ApiServiceState):
    prontuarios: list[Prontuario] = []
    reclusos: list[Recluso] = []
    search_query: str = ""
    current_page: int = 1
    items_per_page: int = 10
    total_items: int = 0
    is_form_open: bool = False
    editing_id: str | None = None
    form_error: str = ""
    form_recluso_id: str = ""
    form_tipo_sanguineo: str = ""
    form_alergias: str = ""
    form_medicacao_continua: str = ""
    form_condicoes_previas: str = ""

    @rx.var
    def total_pages(self) -> int:
        return (self.total_items + self.items_per_page - 1) // self.items_per_page

    @rx.var
    def paginated_prontuarios(self) -> list[Prontuario]:
        return self.prontuarios

    def _reset_form(self):
        self.editing_id = None
        self.form_error = ""
        self.form_recluso_id = self.reclusos[0]["id"] if self.reclusos else ""
        self.form_tipo_sanguineo = ""
        self.form_alergias = ""
        self.form_medicacao_continua = ""
        self.form_condicoes_previas = ""

    @rx.event
    def open_new_form(self):
        self._reset_form()
        self.is_form_open = True

    @rx.event
    def open_edit_form(self, prontuario_id: str):
        self._reset_form()
        prontuario = next(
            (p for p in self.prontuarios if p["id"] == prontuario_id), None
        )
        if prontuario:
            self.editing_id = prontuario["id"]
            self.form_recluso_id = prontuario["recluso_id"]
            self.form_tipo_sanguineo = prontuario["tipo_sanguineo"]
            self.form_alergias = prontuario["alergias"]
            self.form_medicacao_continua = prontuario["medicacao_continua"]
            self.form_condicoes_previas = prontuario["condicoes_previas"]
            self.is_form_open = True

    @rx.event
    def toggle_form(self, is_open: bool):
        self.is_form_open = is_open
        if not is_open:
            self._reset_form()

    @rx.event
    async def load_prontuarios(self):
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
        response = await self.api_get("/prontuarios", params=params)
        if response:
            self.prontuarios = response.get("items", [])
            self.total_items = response.get("total", 0)

    @rx.event
    async def submit_form(self, form_data: dict):
        self.form_error = ""
        if not self.form_recluso_id:
            self.form_error = "O campo Recluso é obrigatório."
            return
        prontuario_data = {
            "recluso_id": self.form_recluso_id,
            "tipo_sanguineo": self.form_tipo_sanguineo,
            "alergias": self.form_alergias,
            "medicacao_continua": self.form_medicacao_continua,
            "condicoes_previas": self.form_condicoes_previas,
        }
        if self.editing_id:
            response = await self.api_put(
                f"/prontuarios/{self.editing_id}", prontuario_data
            )
        else:
            response = await self.api_post("/prontuarios", prontuario_data)
        if response:
            self.is_form_open = False
            self._reset_form()
            yield ProntuarioState.load_prontuarios
            yield rx.toast.success("Prontuário salvo com sucesso!")
        else:
            self.form_error = "Ocorreu um erro ao salvar o prontuário."

    @rx.event
    async def delete_prontuario(self, prontuario_id: str):
        deleted = await self.api_delete(f"/prontuarios/{prontuario_id}")
        if deleted:
            yield ProntuarioState.load_prontuarios
            yield rx.toast.error("Prontuário removido.")

    @rx.event
    def set_search_query(self, query: str):
        self.search_query = query
        self.current_page = 1
        return ProntuarioState.load_prontuarios

    @rx.event
    def next_page(self):
        if self.current_page < self.total_pages:
            self.current_page += 1
            return ProntuarioState.load_prontuarios

    @rx.event
    def prev_page(self):
        if self.current_page > 1:
            self.current_page -= 1
            return ProntuarioState.load_prontuarios