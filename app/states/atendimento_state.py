import reflex as rx
import logging
from typing import TypedDict
from app.services.api_service import ApiServiceState
from app.states.recluso_state import ReclusoState, Recluso


class Atendimento(TypedDict):
    id: str
    recluso_id: str
    recluso_nome: str
    data_hora: str
    tipo_atendimento: str
    diagnostico: str
    tratamento: str
    atendido_por: str


class AtendimentoState(ApiServiceState):
    atendimentos: list[Atendimento] = []
    reclusos: list[Recluso] = []
    search_query: str = ""
    current_page: int = 1
    items_per_page: int = 10
    total_items: int = 0
    is_form_open: bool = False
    editing_id: str | None = None
    form_error: str = ""
    form_recluso_id: str = ""
    form_data_hora: str = ""
    form_tipo_atendimento: str = "Consulta"
    form_diagnostico: str = ""
    form_tratamento: str = ""
    form_atendido_por: str = ""

    @rx.var
    def total_pages(self) -> int:
        return (self.total_items + self.items_per_page - 1) // self.items_per_page

    @rx.var
    def paginated_atendimentos(self) -> list[Atendimento]:
        return self.atendimentos

    def _reset_form(self):
        self.editing_id = None
        self.form_error = ""
        self.form_recluso_id = self.reclusos[0]["id"] if self.reclusos else ""
        self.form_data_hora = ""
        self.form_tipo_atendimento = "Consulta"
        self.form_diagnostico = ""
        self.form_tratamento = ""
        self.form_atendido_por = ""

    @rx.event
    def open_new_form(self):
        self._reset_form()
        self.is_form_open = True

    @rx.event
    def open_edit_form(self, atendimento_id: str):
        self._reset_form()
        atendimento = next(
            (a for a in self.atendimentos if a["id"] == atendimento_id), None
        )
        if atendimento:
            self.editing_id = atendimento["id"]
            self.form_recluso_id = atendimento["recluso_id"]
            self.form_data_hora = atendimento["data_hora"]
            self.form_tipo_atendimento = atendimento["tipo_atendimento"]
            self.form_diagnostico = atendimento["diagnostico"]
            self.form_tratamento = atendimento["tratamento"]
            self.form_atendido_por = atendimento["atendido_por"]
            self.is_form_open = True

    @rx.event
    def toggle_form(self, is_open: bool):
        self.is_form_open = is_open
        if not is_open:
            self._reset_form()

    @rx.event
    async def load_atendimentos(self):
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
        response = await self.api_get("/atendimentos", params=params)
        if response:
            self.atendimentos = response.get("items", [])
            self.total_items = response.get("total", 0)

    @rx.event
    async def submit_form(self, form_data: dict):
        self.form_error = ""
        if (
            not self.form_recluso_id
            or not self.form_data_hora
            or (not self.form_atendido_por)
        ):
            self.form_error = "Recluso, Data/Hora e Atendido Por são obrigatórios."
            return
        atendimento_data = {
            "recluso_id": self.form_recluso_id,
            "data_hora": self.form_data_hora,
            "tipo_atendimento": self.form_tipo_atendimento,
            "diagnostico": self.form_diagnostico,
            "tratamento": self.form_tratamento,
            "atendido_por": self.form_atendido_por,
        }
        if self.editing_id:
            response = await self.api_put(
                f"/atendimentos/{self.editing_id}", atendimento_data
            )
        else:
            response = await self.api_post("/atendimentos", atendimento_data)
        if response:
            self.is_form_open = False
            self._reset_form()
            yield AtendimentoState.load_atendimentos
            yield rx.toast.success("Atendimento salvo com sucesso!")
        else:
            self.form_error = "Ocorreu um erro ao salvar o atendimento."

    @rx.event
    async def delete_atendimento(self, atendimento_id: str):
        deleted = await self.api_delete(f"/atendimentos/{atendimento_id}")
        if deleted:
            yield AtendimentoState.load_atendimentos
            yield rx.toast.error("Atendimento removido.")

    @rx.event
    def set_search_query(self, query: str):
        self.search_query = query
        self.current_page = 1
        return AtendimentoState.load_atendimentos

    @rx.event
    def next_page(self):
        if self.current_page < self.total_pages:
            self.current_page += 1
            return AtendimentoState.load_atendimentos

    @rx.event
    def prev_page(self):
        if self.current_page > 1:
            self.current_page -= 1
            return AtendimentoState.load_atendimentos