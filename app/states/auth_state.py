import reflex as rx
from app.services.api_service import ApiServiceState


class AuthState(ApiServiceState):
    error_message: str = ""
    is_loading: bool = False

    @rx.var
    def is_logged_in(self) -> bool:
        return self.token is not None

    @rx.event
    def on_submit(self, form_data: dict):
        return AuthState.handle_login(form_data)

    @rx.event
    async def handle_login(self, form_data: dict):
        """Handle the login logic."""
        self.is_loading = True
        self.error_message = ""
        yield
        response = await self.api_post(
            "/auth/login",
            data={
                "username": form_data.get("email"),
                "password": form_data.get("password"),
            },
        )
        self.is_loading = False
        if response and "access_token" in response:
            self.token = response["access_token"]
            yield rx.redirect("/dashboard")
        else:
            self.error_message = "Email ou senha inválidos."
            self.token = None
            yield

    @rx.event
    def logout(self):
        self.token = None
        return rx.redirect("/")

    @rx.event
    async def check_login(self):
        if not self.is_hydrated:
            return
        if not self.is_logged_in:
            return rx.redirect("/")