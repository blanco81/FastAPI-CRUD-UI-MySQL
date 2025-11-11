import reflex as rx
import logging
from typing import TypedDict, Literal
from app.services.api_service import ApiServiceState


class Instituicao(TypedDict):
    id: str
    nome: str
    tipo: Literal["estadual", "federal"]
    capacidade: int
    nivel_seguranca: Literal["mínima", "média", "máxima"]
    endereco: str


class InstituicaoState(ApiServiceState):
    instituicoes: list[Instituicao] = []
    search_query: str = ""
    current_page: int = 1
    items_per_page: int = 10
    total_items: int = 0
    is_form_open: bool = False
    editing_id: str | None = None
    form_nome: str = ""
    form_tipo: str = "estadual"
    form_capacidade: str = ""
    form_nivel_seguranca: str = "minima"
    form_endereco: str = ""
    form_error: str = ""

    @rx.var
    def total_pages(self) -> int:
        return (self.total_items + self.items_per_page - 1) // self.items_per_page

    @rx.var
    def paginated_instituicoes(self) -> list[Instituicao]:
        return self.instituicoes

    def _reset_form(self):
        self.editing_id = None
        self.form_nome = ""
        self.form_tipo = "estadual"
        self.form_capacidade = ""
        self.form_nivel_seguranca = "minima"
        self.form_endereco = ""
        self.form_error = ""

    @rx.event
    def open_new_form(self):
        self._reset_form()
        self.is_form_open = True

    @rx.event
    def open_edit_form(self, inst_id: str):
        self._reset_form()
        inst = next((i for i in self.instituicoes if i["id"] == inst_id), None)
        if inst:
            self.editing_id = inst["id"]
            self.form_nome = inst["nome"]
            self.form_tipo = inst["tipo"]
            self.form_capacidade = str(inst["capacidade"])
            self.form_nivel_seguranca = (
                inst["nivel_seguranca"].replace("á", "a").replace("é", "e")
            )
            self.form_endereco = inst["endereco"]
            self.is_form_open = True

    @rx.event
    def toggle_form(self, is_open: bool):
        self.is_form_open = is_open
        if not is_open:
            self._reset_form()

    @rx.event
    async def load_instituicoes(self):
        params = {
            "skip": (self.current_page - 1) * self.items_per_page,
            "limit": self.items_per_page,
            "search": self.search_query,
        }
        response = await self.api_get("/instituicoes", params=params)
        if response:
            self.instituicoes = response.get("items", [])
            self.total_items = response.get("total", 0)

    @rx.event
    async def submit_form(self, form_data: dict):
        self.form_error = ""
        try:
            capacidade = int(self.form_capacidade)
            if not self.form_nome or not self.form_endereco:
                self.form_error = "Nome e endereço são obrigatórios."
                return
            if capacidade <= 0:
                self.form_error = "Capacidade deve ser um número positivo."
                return
        except ValueError as e:
            self.form_error = "Capacidade deve ser um número válido."
            logging.exception(f"Error parsing capacidade: {e}")
            return
        inst_data = {
            "nome": self.form_nome,
            "tipo": self.form_tipo,
            "capacidade": capacidade,
            "nivel_seguranca": self.form_nivel_seguranca,
            "endereco": self.form_endereco,
        }
        if self.editing_id:
            response = await self.api_put(f"/instituicoes/{self.editing_id}", inst_data)
        else:
            response = await self.api_post("/instituicoes", inst_data)
        if response:
            self.is_form_open = False
            self._reset_form()
            yield InstituicaoState.load_instituicoes
            yield rx.toast.success("Instituição salva com sucesso!")
        else:
            self.form_error = "Ocorreu um erro ao salvar a instituição."

    @rx.event
    async def delete_instituicao(self, inst_id: str):
        deleted = await self.api_delete(f"/instituicoes/{inst_id}")
        if deleted:
            yield InstituicaoState.load_instituicoes
            yield rx.toast.error("Instituição removida.")

    @rx.event
    def set_search_query(self, query: str):
        self.search_query = query
        self.current_page = 1
        return InstituicaoState.load_instituicoes

    @rx.event
    def next_page(self):
        if self.current_page < self.total_pages:
            self.current_page += 1
            return InstituicaoState.load_instituicoes

    @rx.event
    def prev_page(self):
        if self.current_page > 1:
            self.current_page -= 1
            return InstituicaoState.load_instituicoes