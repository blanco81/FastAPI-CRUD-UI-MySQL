import reflex as rx
from app.components.template import template
from app.states.log_state import LogState


def table_header() -> rx.Component:
    headers = ["Timestamp", "Usuário", "Ação", "Detalhes"]
    return rx.el.thead(
        rx.el.tr(
            rx.foreach(
                headers,
                lambda h: rx.el.th(
                    h,
                    class_name="px-4 py-3 text-left text-sm font-semibold text-gray-700",
                ),
            ),
            class_name="bg-gray-50 border-b",
        )
    )


def table_row(log: dict) -> rx.Component:
    return rx.el.tr(
        rx.el.td(log["timestamp"], class_name="px-4 py-3 text-sm text-gray-600"),
        rx.el.td(log["user_email"], class_name="px-4 py-3 text-sm text-gray-600"),
        rx.el.td(log["action"], class_name="px-4 py-3 text-sm text-gray-600"),
        rx.el.td(
            log["details"],
            class_name="px-4 py-3 text-sm text-gray-600 max-w-md truncate",
        ),
        class_name="border-b hover:bg-gray-50",
    )


def pagination_controls() -> rx.Component:
    return rx.el.div(
        rx.el.span(
            LogState.current_page.to_string()
            + " / "
            + LogState.total_pages.to_string(),
            class_name="text-sm text-gray-600",
        ),
        rx.el.div(
            rx.el.button(
                rx.icon("chevron-left", class_name="h-4 w-4"),
                on_click=LogState.prev_page,
                disabled=LogState.current_page <= 1,
                class_name="p-2 rounded-md hover:bg-gray-100 disabled:opacity-50",
            ),
            rx.el.button(
                rx.icon("chevron-right", class_name="h-4 w-4"),
                on_click=LogState.next_page,
                disabled=LogState.current_page >= LogState.total_pages,
                class_name="p-2 rounded-md hover:bg-gray-100 disabled:opacity-50",
            ),
            class_name="flex items-center gap-2",
        ),
        class_name="flex items-center justify-between mt-4",
    )


def logs_content() -> rx.Component:
    return rx.el.div(
        rx.el.h1(
            "Registros de Atividade (Logs)",
            class_name="text-3xl font-bold text-gray-900 mb-6",
        ),
        rx.el.div(
            rx.el.input(
                placeholder="Pesquisar por usuário, ação ou detalhes...",
                on_change=LogState.set_search_query,
                class_name="block w-full max-w-sm rounded-md border-gray-300 shadow-sm focus:border-emerald-500 focus:ring-emerald-500 sm:text-sm",
                default_value=LogState.search_query,
            ),
            class_name="mb-4",
        ),
        rx.el.div(
            rx.el.table(
                table_header(),
                rx.el.tbody(rx.foreach(LogState.paginated_logs, table_row)),
                class_name="w-full table-auto",
            ),
            class_name="bg-white rounded-lg shadow-sm border border-gray-100 overflow-hidden",
        ),
        pagination_controls(),
        class_name="p-4 sm:p-6",
        on_mount=LogState.load_logs,
    )


@template
def logs_page() -> rx.Component:
    return logs_content()