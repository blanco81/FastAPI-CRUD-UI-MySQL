import reflex as rx


class SidebarState(rx.State):
    nav_items: list[dict[str, str]] = [
        {"label": "Dashboard", "icon": "layout-dashboard", "href": "/dashboard"},
        {"label": "Instituições", "icon": "building-2", "href": "/institutions"},
        {"label": "Funcionários", "icon": "users", "href": "/employees"},
        {"label": "Reclusos", "icon": "user-x", "href": "/inmates"},
        {"label": "Visitas", "icon": "calendar-heart", "href": "/visits"},
        {"label": "Saúde", "icon": "heart-pulse", "href": "/health"},
        {"label": "Prontuários", "icon": "file-text", "href": "/health-records"},
        {"label": "Atendimentos", "icon": "stethoscope", "href": "/medical-care"},
        {"label": "Usuários", "icon": "user-cog", "href": "/users"},
        {"label": "Logs", "icon": "history", "href": "/logs"},
    ]