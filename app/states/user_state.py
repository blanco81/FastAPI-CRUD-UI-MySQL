import reflex as rx
import logging
from typing import TypedDict, Literal
from app.services.api_service import ApiServiceState


class User(TypedDict):
    id: str
    nome: str
    email: str
    nivel_acesso: Literal["admin", "operador", "visualizador"]


class UserState(ApiServiceState):
    users: list[User] = []
    search_query: str = ""
    current_page: int = 1
    items_per_page: int = 10
    total_items: int = 0
    is_form_open: bool = False
    editing_id: str | None = None
    form_error: str = ""
    form_nome: str = ""
    form_email: str = ""
    form_password: str = ""
    form_nivel_acesso: str = "visualizador"

    @rx.var
    def total_pages(self) -> int:
        return (self.total_items + self.items_per_page - 1) // self.items_per_page

    @rx.var
    def paginated_users(self) -> list[User]:
        return self.users

    def _reset_form(self):
        self.editing_id = None
        self.form_error = ""
        self.form_nome = ""
        self.form_email = ""
        self.form_password = ""
        self.form_nivel_acesso = "visualizador"

    @rx.event
    def open_new_form(self):
        self._reset_form()
        self.is_form_open = True

    @rx.event
    def open_edit_form(self, user_id: str):
        self._reset_form()
        user = next((u for u in self.users if u["id"] == user_id), None)
        if user:
            self.editing_id = user["id"]
            self.form_nome = user["nome"]
            self.form_email = user["email"]
            self.form_nivel_acesso = user["nivel_acesso"]
            self.form_password = ""
            self.is_form_open = True

    @rx.event
    def toggle_form(self, is_open: bool):
        self.is_form_open = is_open
        if not is_open:
            self._reset_form()

    @rx.event
    async def load_users(self):
        params = {
            "skip": (self.current_page - 1) * self.items_per_page,
            "limit": self.items_per_page,
            "search": self.search_query,
        }
        response = await self.api_get("/usuarios", params=params)
        if response:
            self.users = response.get("items", [])
            self.total_items = response.get("total", 0)

    @rx.event
    async def submit_form(self, form_data: dict):
        self.form_error = ""
        if not self.form_nome or not self.form_email:
            self.form_error = "Nome e Email são obrigatórios."
            return
        if not self.editing_id and (not self.form_password):
            self.form_error = "A senha é obrigatória para novos usuários."
            return
        user_data = {
            "nome": self.form_nome,
            "email": self.form_email,
            "nivel_acesso": self.form_nivel_acesso,
        }
        if self.form_password:
            user_data["password"] = self.form_password
        if self.editing_id:
            response = await self.api_put(f"/usuarios/{self.editing_id}", user_data)
        else:
            response = await self.api_post("/usuarios", user_data)
        if response:
            self.is_form_open = False
            self._reset_form()
            yield UserState.load_users
            yield rx.toast.success("Usuário salvo com sucesso!")
        else:
            self.form_error = "Ocorreu um erro ao salvar o usuário."

    @rx.event
    async def delete_user(self, user_id: str):
        deleted = await self.api_delete(f"/usuarios/{user_id}")
        if deleted:
            yield UserState.load_users
            yield rx.toast.error("Usuário removido.")

    @rx.event
    def set_search_query(self, query: str):
        self.search_query = query
        self.current_page = 1
        return UserState.load_users

    @rx.event
    def next_page(self):
        if self.current_page < self.total_pages:
            self.current_page += 1
            return UserState.load_users

    @rx.event
    def prev_page(self):
        if self.current_page > 1:
            self.current_page -= 1
            return UserState.load_users