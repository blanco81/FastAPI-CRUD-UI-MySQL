import reflex as rx
from app.components.template import template
from app.states.user_state import UserState


def form_field(
    label: str, placeholder: str, name: str, value: rx.Var, type: str = "text"
) -> rx.Component:
    return rx.el.div(
        rx.el.label(
            label, html_for=name, class_name="block text-sm font-medium text-gray-700"
        ),
        rx.el.input(
            id=name,
            name=name,
            placeholder=placeholder,
            default_value=value,
            on_change=getattr(UserState, f"set_form_{name}"),
            type=type,
            class_name="mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-emerald-500 focus:ring-emerald-500 sm:text-sm",
        ),
        class_name="col-span-1",
    )


def form_select(
    label: str, name: str, value: rx.Var, options: list[str]
) -> rx.Component:
    return rx.el.div(
        rx.el.label(
            label, html_for=name, class_name="block text-sm font-medium text-gray-700"
        ),
        rx.el.select(
            rx.foreach(options, lambda opt: rx.el.option(opt, value=opt.lower())),
            id=name,
            name=name,
            value=value,
            on_change=getattr(UserState, f"set_form_{name}"),
            class_name="mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-emerald-500 focus:ring-emerald-500 sm:text-sm",
        ),
        class_name="col-span-1",
    )


def modal_form() -> rx.Component:
    return rx.cond(
        UserState.is_form_open,
        rx.el.div(
            rx.el.div(
                rx.el.form(
                    rx.el.h2(
                        rx.cond(UserState.editing_id, "Editar Usuário", "Novo Usuário"),
                        class_name="text-lg font-semibold mb-4",
                    ),
                    rx.el.div(
                        form_field(
                            "Nome", "Nome completo", "nome", UserState.form_nome
                        ),
                        form_field(
                            "Email",
                            "email@example.com",
                            "email",
                            UserState.form_email,
                            type="email",
                        ),
                        form_field(
                            "Senha",
                            "••••••••",
                            "password",
                            UserState.form_password,
                            type="password",
                        ),
                        form_select(
                            "Nível de Acesso",
                            "nivel_acesso",
                            UserState.form_nivel_acesso,
                            ["Admin", "Operador", "Visualizador"],
                        ),
                        class_name="grid grid-cols-2 gap-4",
                    ),
                    rx.cond(
                        UserState.form_error != "",
                        rx.el.div(
                            rx.icon("badge-alert", class_name="h-4 w-4 text-red-500"),
                            rx.el.p(
                                UserState.form_error, class_name="text-sm text-red-600"
                            ),
                            class_name="flex items-center gap-2 mt-4 p-2 bg-red-50 border border-red-200 rounded-md",
                        ),
                    ),
                    rx.el.div(
                        rx.el.button(
                            "Cancelar",
                            type="button",
                            on_click=UserState.toggle_form(False),
                            class_name="px-4 py-2 border rounded-md text-sm font-medium",
                        ),
                        rx.el.button(
                            "Salvar",
                            type="submit",
                            class_name="ml-2 px-4 py-2 bg-emerald-600 text-white rounded-md text-sm font-medium hover:bg-emerald-700",
                        ),
                        class_name="flex justify-end mt-6",
                    ),
                    on_submit=UserState.submit_form,
                    reset_on_submit=True,
                ),
                class_name="bg-white rounded-xl shadow-2xl p-6 w-full max-w-2xl z-50",
            ),
            class_name="fixed inset-0 bg-black/50 backdrop-blur-sm z-40 flex items-center justify-center",
            on_click=UserState.toggle_form(False),
        ),
    )


def table_header() -> rx.Component:
    headers = ["Nome", "Email", "Nível de Acesso", "Ações"]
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


def nivel_acesso_badge(nivel: str) -> rx.Component:
    color_class = rx.match(
        nivel,
        ("admin", "bg-red-100 text-red-800"),
        ("operador", "bg-yellow-100 text-yellow-800"),
        ("visualizador", "bg-blue-100 text-blue-800"),
        "bg-gray-100 text-gray-800",
    )
    return rx.el.span(
        nivel.capitalize(),
        class_name=f"px-2 inline-flex text-xs leading-5 font-semibold rounded-full {color_class}",
    )


def table_row(user: dict) -> rx.Component:
    return rx.el.tr(
        rx.el.td(user["nome"], class_name="px-4 py-3 text-sm text-gray-600"),
        rx.el.td(user["email"], class_name="px-4 py-3 text-sm text-gray-600"),
        rx.el.td(
            nivel_acesso_badge(user["nivel_acesso"]),
            class_name="px-4 py-3 text-sm text-gray-600",
        ),
        rx.el.td(
            rx.el.button(
                rx.icon("pencil", class_name="h-4 w-4"),
                on_click=lambda: UserState.open_edit_form(user["id"]),
                class_name="p-2 text-gray-500 hover:text-emerald-600",
            ),
            rx.el.button(
                rx.icon("trash-2", class_name="h-4 w-4"),
                on_click=lambda: UserState.delete_user(user["id"]),
                class_name="p-2 text-gray-500 hover:text-red-600",
            ),
            class_name="px-4 py-3 text-sm",
        ),
        class_name="border-b hover:bg-gray-50",
    )


def pagination_controls() -> rx.Component:
    return rx.el.div(
        rx.el.span(
            UserState.current_page.to_string()
            + " / "
            + UserState.total_pages.to_string(),
            class_name="text-sm text-gray-600",
        ),
        rx.el.div(
            rx.el.button(
                rx.icon("chevron-left", class_name="h-4 w-4"),
                on_click=UserState.prev_page,
                disabled=UserState.current_page <= 1,
                class_name="p-2 rounded-md hover:bg-gray-100 disabled:opacity-50",
            ),
            rx.el.button(
                rx.icon("chevron-right", class_name="h-4 w-4"),
                on_click=UserState.next_page,
                disabled=UserState.current_page >= UserState.total_pages,
                class_name="p-2 rounded-md hover:bg-gray-100 disabled:opacity-50",
            ),
            class_name="flex items-center gap-2",
        ),
        class_name="flex items-center justify-between mt-4",
    )


def usuarios_content() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.h1(
                "Usuários do Sistema", class_name="text-3xl font-bold text-gray-900"
            ),
            rx.el.button(
                rx.icon("plus", class_name="mr-2 h-4 w-4"),
                "Novo Usuário",
                on_click=UserState.open_new_form,
                class_name="inline-flex items-center justify-center whitespace-nowrap rounded-md text-sm font-medium bg-emerald-600 text-white shadow hover:bg-emerald-700 h-9 px-4 py-2",
            ),
            class_name="flex items-center justify-between mb-6",
        ),
        rx.el.div(
            rx.el.input(
                placeholder="Pesquisar por nome ou email...",
                on_change=UserState.set_search_query,
                class_name="block w-full max-w-sm rounded-md border-gray-300 shadow-sm focus:border-emerald-500 focus:ring-emerald-500 sm:text-sm",
                default_value=UserState.search_query,
            ),
            class_name="mb-4",
        ),
        rx.el.div(
            rx.el.table(
                table_header(),
                rx.el.tbody(rx.foreach(UserState.paginated_users, table_row)),
                class_name="w-full table-auto",
            ),
            class_name="bg-white rounded-lg shadow-sm border border-gray-100 overflow-hidden",
        ),
        pagination_controls(),
        modal_form(),
        class_name="p-4 sm:p-6",
        on_mount=UserState.load_users,
    )


@template
def usuarios_page() -> rx.Component:
    return usuarios_content()