import reflex as rx
from app.states.sidebar_state import SidebarState


def nav_item(item: dict) -> rx.Component:
    is_active = rx.Var.create(f"self.router.page.path == '{item['href']}'")
    return rx.el.a(
        rx.icon(item["icon"], class_name="h-5 w-5"),
        rx.el.span(item["label"]),
        href=item.get("href", "#"),
        class_name=rx.cond(
            is_active,
            "flex items-center gap-3 rounded-lg px-3 py-2 text-emerald-600 bg-emerald-50 transition-all hover:text-emerald-700",
            "flex items-center gap-3 rounded-lg px-3 py-2 text-gray-500 transition-all hover:text-gray-900",
        ),
    )


from app.states.auth_state import AuthState


def sidebar() -> rx.Component:
    return rx.el.aside(
        rx.el.div(
            rx.el.div(
                rx.el.a(
                    rx.icon("grip", class_name="h-6 w-6 text-emerald-600"),
                    rx.el.span("Sistema Prisional", class_name="font-bold"),
                    href="/dashboard",
                    class_name="flex items-center gap-2 text-lg font-semibold",
                ),
                class_name="flex h-16 shrink-0 items-center border-b px-6",
            ),
            rx.el.nav(
                rx.foreach(SidebarState.nav_items, nav_item),
                class_name="flex-1 overflow-auto py-4 px-2",
            ),
            rx.el.div(
                rx.el.button(
                    rx.icon("log-out", class_name="h-5 w-5"),
                    "Sair",
                    on_click=AuthState.logout,
                    class_name="flex items-center gap-3 rounded-lg px-3 py-2 text-gray-500 transition-all hover:text-gray-900 w-full",
                ),
                class_name="mt-auto p-4 border-t",
            ),
        ),
        class_name="hidden border-r bg-gray-100/40 lg:flex flex-col",
    )