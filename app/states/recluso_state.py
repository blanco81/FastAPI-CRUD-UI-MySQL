import reflex as rx
import logging
from typing import TypedDict, Literal
from app.services.api_service import ApiServiceState
from app.states.instituicao_state import InstituicaoState, Instituicao


class Recluso(TypedDict):
    id: str
    nome: str
    foto: str | None
    data_nascimento: str
    cpf: str
    municipio_origem: str
    provincia_origem: str
    cela_alocacao: str
    tipo_crime: str
    tipo_regime: Literal["fechado", "semi-aberto", "aberto"]
    reincidente: bool
    data_entrada: str
    data_saida_prevista: str
    observacoes: str
    instituicao_id: str
    instituicao_nome: str


class ReclusoState(ApiServiceState):
    reclusos: list[Recluso] = []
    instituicoes: list[Instituicao] = []
    search_query: str = ""
    filter_regime: str = "todos"
    current_page: int = 1
    items_per_page: int = 10
    total_items: int = 0
    is_form_open: bool = False
    editing_id: str | None = None
    form_error: str = ""
    form_nome: str = ""
    form_foto: str = ""
    form_data_nascimento: str = ""
    form_cpf: str = ""
    form_municipio_origem: str = ""
    form_provincia_origem: str = ""
    form_cela_alocacao: str = ""
    form_tipo_crime: str = ""
    form_tipo_regime: str = "fechado"
    form_reincidente: bool = False
    form_data_entrada: str = ""
    form_data_saida_prevista: str = ""
    form_observacoes: str = ""
    form_instituicao_id: str = ""

    @rx.var
    def total_pages(self) -> int:
        return (self.total_items + self.items_per_page - 1) // self.items_per_page

    @rx.var
    def paginated_reclusos(self) -> list[Recluso]:
        return self.reclusos

    def _reset_form(self):
        self.editing_id = None
        self.form_error = ""
        self.form_nome = ""
        self.form_foto = ""
        self.form_data_nascimento = ""
        self.form_cpf = ""
        self.form_municipio_origem = ""
        self.form_provincia_origem = ""
        self.form_cela_alocacao = ""
        self.form_tipo_crime = ""
        self.form_tipo_regime = "fechado"
        self.form_reincidente = False
        self.form_data_entrada = ""
        self.form_data_saida_prevista = ""
        self.form_observacoes = ""
        self.form_instituicao_id = (
            self.instituicoes[0]["id"] if self.instituicoes else ""
        )

    @rx.event
    def open_new_form(self):
        self._reset_form()
        self.is_form_open = True

    @rx.event
    def open_edit_form(self, recluso_id: str):
        self._reset_form()
        recluso = next((r for r in self.reclusos if r["id"] == recluso_id), None)
        if recluso:
            self.editing_id = recluso["id"]
            self.form_nome = recluso["nome"]
            self.form_foto = recluso.get("foto", "")
            self.form_data_nascimento = recluso["data_nascimento"].split("T")[0]
            self.form_cpf = recluso["cpf"]
            self.form_municipio_origem = recluso["municipio_origem"]
            self.form_provincia_origem = recluso["provincia_origem"]
            self.form_cela_alocacao = recluso["cela_alocacao"]
            self.form_tipo_crime = recluso["tipo_crime"]
            self.form_tipo_regime = recluso["tipo_regime"]
            self.form_reincidente = recluso["reincidente"]
            self.form_data_entrada = recluso["data_entrada"].split("T")[0]
            self.form_data_saida_prevista = recluso["data_saida_prevista"].split("T")[0]
            self.form_observacoes = recluso["observacoes"]
            self.form_instituicao_id = recluso["instituicao_id"]
            self.is_form_open = True

    @rx.event
    def toggle_form(self, is_open: bool):
        self.is_form_open = is_open
        if not is_open:
            self._reset_form()

    @rx.event
    async def load_reclusos(self):
        inst_state = await self.get_state(InstituicaoState)
        await inst_state.load_instituicoes()
        self.instituicoes = inst_state.instituicoes
        if self.instituicoes and (not self.form_instituicao_id):
            self.form_instituicao_id = self.instituicoes[0]["id"]
        params = {
            "skip": (self.current_page - 1) * self.items_per_page,
            "limit": self.items_per_page,
            "search": self.search_query,
            "regime": self.filter_regime if self.filter_regime != "todos" else None,
        }
        params = {k: v for k, v in params.items() if v is not None}
        response = await self.api_get("/reclusos", params=params)
        if response:
            self.reclusos = response.get("items", [])
            self.total_items = response.get("total", 0)

    @rx.event
    async def submit_form(self, form_data: dict):
        self.form_error = ""
        required_fields = [
            self.form_nome,
            self.form_cpf,
            self.form_data_entrada,
            self.form_instituicao_id,
        ]
        if not all(required_fields):
            self.form_error = (
                "Nome, CPF, Data de Entrada e Instituição são obrigatórios."
            )
            return
        recluso_data = {
            "nome": self.form_nome,
            "foto": self.form_foto,
            "data_nascimento": self.form_data_nascimento,
            "cpf": self.form_cpf,
            "municipio_origem": self.form_municipio_origem,
            "provincia_origem": self.form_provincia_origem,
            "cela_alocacao": self.form_cela_alocacao,
            "tipo_crime": self.form_tipo_crime,
            "tipo_regime": self.form_tipo_regime,
            "reincidente": self.form_reincidente,
            "data_entrada": self.form_data_entrada,
            "data_saida_prevista": self.form_data_saida_prevista,
            "observacoes": self.form_observacoes,
            "instituicao_id": self.form_instituicao_id,
        }
        if self.editing_id:
            response = await self.api_put(f"/reclusos/{self.editing_id}", recluso_data)
        else:
            response = await self.api_post("/reclusos", recluso_data)
        if response:
            self.is_form_open = False
            self._reset_form()
            yield ReclusoState.load_reclusos
            yield rx.toast.success("Recluso salvo com sucesso!")
        else:
            self.form_error = "Ocorreu um erro ao salvar o recluso."

    @rx.event
    async def delete_recluso(self, recluso_id: str):
        deleted = await self.api_delete(f"/reclusos/{recluso_id}")
        if deleted:
            yield ReclusoState.load_reclusos
            yield rx.toast.error("Recluso removido.")

    @rx.event
    def set_search_query(self, query: str):
        self.search_query = query
        self.current_page = 1
        return ReclusoState.load_reclusos

    @rx.event
    def set_filter_regime(self, regime: str):
        self.filter_regime = regime
        self.current_page = 1
        return ReclusoState.load_reclusos

    @rx.event
    def next_page(self):
        if self.current_page < self.total_pages:
            self.current_page += 1
            return ReclusoState.load_reclusos

    @rx.event
    def prev_page(self):
        if self.current_page > 1:
            self.current_page -= 1
            return ReclusoState.load_reclusos