import reflex as rx
import logging
from typing import TypedDict, Literal
from app.services.api_service import ApiServiceState
from app.states.instituicao_state import InstituicaoState, Instituicao


class Funcionario(TypedDict):
    id: str
    nome: str
    foto: str | None
    data_nascimento: str
    ocupacao: str
    telefone: str
    email: str
    endereco: str
    instituicao_id: str
    instituicao_nome: str


class EmployeeState(ApiServiceState):
    employees: list[Funcionario] = []
    instituicoes: list[Instituicao] = []
    search_query: str = ""
    current_page: int = 1
    items_per_page: int = 10
    total_items: int = 0
    is_form_open: bool = False
    editing_id: str | None = None
    form_nome: str = ""
    form_foto: str = ""
    form_data_nascimento: str = ""
    form_ocupacao: str = ""
    form_telefone: str = ""
    form_email: str = ""
    form_endereco: str = ""
    form_instituicao_id: str = ""
    form_error: str = ""

    @rx.var
    def total_pages(self) -> int:
        return (self.total_items + self.items_per_page - 1) // self.items_per_page

    @rx.var
    def paginated_employees(self) -> list[Funcionario]:
        return self.employees

    def _reset_form(self):
        self.editing_id = None
        self.form_nome = ""
        self.form_foto = ""
        self.form_data_nascimento = ""
        self.form_ocupacao = ""
        self.form_telefone = ""
        self.form_email = ""
        self.form_endereco = ""
        self.form_instituicao_id = (
            self.instituicoes[0]["id"] if self.instituicoes else ""
        )
        self.form_error = ""

    @rx.event
    def open_new_form(self):
        self._reset_form()
        self.is_form_open = True

    @rx.event
    def open_edit_form(self, emp_id: str):
        self._reset_form()
        emp = next((e for e in self.employees if e["id"] == emp_id), None)
        if emp:
            self.editing_id = emp["id"]
            self.form_nome = emp["nome"]
            self.form_foto = emp.get("foto", "")
            self.form_data_nascimento = emp["data_nascimento"].split("T")[0]
            self.form_ocupacao = emp["ocupacao"]
            self.form_telefone = emp["telefone"]
            self.form_email = emp["email"]
            self.form_endereco = emp["endereco"]
            self.form_instituicao_id = emp["instituicao_id"]
            self.is_form_open = True

    @rx.event
    def toggle_form(self, is_open: bool):
        self.is_form_open = is_open
        if not is_open:
            self._reset_form()

    @rx.event
    async def load_employees(self):
        inst_state = await self.get_state(InstituicaoState)
        await inst_state.load_instituicoes()
        self.instituicoes = inst_state.instituicoes
        if self.instituicoes and (not self.form_instituicao_id):
            self.form_instituicao_id = self.instituicoes[0]["id"]
        params = {
            "skip": (self.current_page - 1) * self.items_per_page,
            "limit": self.items_per_page,
            "search": self.search_query,
        }
        response = await self.api_get("/funcionarios", params=params)
        if response:
            self.employees = response.get("items", [])
            self.total_items = response.get("total", 0)

    @rx.event
    async def submit_form(self, form_data: dict):
        self.form_error = ""
        if not all(
            [
                self.form_nome,
                self.form_data_nascimento,
                self.form_ocupacao,
                self.form_instituicao_id,
            ]
        ):
            self.form_error = (
                "Nome, Data de Nascimento, Ocupação e Instituição são obrigatórios."
            )
            return
        employee_data = {
            "nome": self.form_nome,
            "foto": self.form_foto,
            "data_nascimento": self.form_data_nascimento,
            "ocupacao": self.form_ocupacao,
            "telefone": self.form_telefone,
            "email": self.form_email,
            "endereco": self.form_endereco,
            "instituicao_id": self.form_instituicao_id,
        }
        if self.editing_id:
            response = await self.api_put(
                f"/funcionarios/{self.editing_id}", employee_data
            )
        else:
            response = await self.api_post("/funcionarios", employee_data)
        if response:
            self.is_form_open = False
            self._reset_form()
            yield EmployeeState.load_employees
            yield rx.toast.success("Funcionário salvo com sucesso!")
        else:
            self.form_error = "Ocorreu um erro ao salvar o funcionário."

    @rx.event
    async def delete_employee(self, emp_id: str):
        deleted = await self.api_delete(f"/funcionarios/{emp_id}")
        if deleted:
            yield EmployeeState.load_employees
            yield rx.toast.error("Funcionário removido.")

    @rx.event
    def set_search_query(self, query: str):
        self.search_query = query
        self.current_page = 1
        return EmployeeState.load_employees

    @rx.event
    def next_page(self):
        if self.current_page < self.total_pages:
            self.current_page += 1
            return EmployeeState.load_employees

    @rx.event
    def prev_page(self):
        if self.current_page > 1:
            self.current_page -= 1
            return EmployeeState.load_employees