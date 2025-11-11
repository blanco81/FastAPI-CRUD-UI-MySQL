import reflex as rx
from app.components.template import template
from app.states.employee_state import EmployeeState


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
            on_change=getattr(EmployeeState, f"set_form_{name}"),
            type=type,
            class_name="mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-emerald-500 focus:ring-emerald-500 sm:text-sm",
        ),
        class_name="col-span-1",
    )


def form_select(label: str, name: str, value: rx.Var) -> rx.Component:
    return rx.el.div(
        rx.el.label(
            label, html_for=name, class_name="block text-sm font-medium text-gray-700"
        ),
        rx.el.select(
            rx.foreach(
                EmployeeState.instituicoes,
                lambda inst: rx.el.option(inst["nome"], value=inst["id"]),
            ),
            id=name,
            name=name,
            value=value,
            on_change=getattr(EmployeeState, f"set_form_{name}"),
            class_name="mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-emerald-500 focus:ring-emerald-500 sm:text-sm",
        ),
        class_name="col-span-1",
    )


def modal_form() -> rx.Component:
    return rx.cond(
        EmployeeState.is_form_open,
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    rx.el.form(
                        rx.el.h2(
                            rx.cond(
                                EmployeeState.editing_id,
                                "Editar Funcionário",
                                "Novo Funcionário",
                            ),
                            class_name="text-lg font-semibold mb-4",
                        ),
                        rx.el.div(
                            form_field(
                                "Nome Completo",
                                "Nome do funcionário",
                                "nome",
                                EmployeeState.form_nome,
                            ),
                            form_field(
                                "Foto (URL)",
                                "https://...",
                                "foto",
                                EmployeeState.form_foto,
                            ),
                            form_field(
                                "Data de Nascimento",
                                "DD/MM/AAAA",
                                "data_nascimento",
                                EmployeeState.form_data_nascimento,
                                type="date",
                            ),
                            form_field(
                                "Ocupação",
                                "Cargo ou função",
                                "ocupacao",
                                EmployeeState.form_ocupacao,
                            ),
                            form_field(
                                "Telefone",
                                "(XX) XXXXX-XXXX",
                                "telefone",
                                EmployeeState.form_telefone,
                            ),
                            form_field(
                                "Email",
                                "email@example.com",
                                "email",
                                EmployeeState.form_email,
                                type="email",
                            ),
                            form_select(
                                "Instituição",
                                "instituicao_id",
                                EmployeeState.form_instituicao_id,
                            ),
                            form_field(
                                "Endereço",
                                "Endereço completo",
                                "endereco",
                                EmployeeState.form_endereco,
                            ),
                            class_name="grid grid-cols-2 gap-4",
                        ),
                        rx.cond(
                            EmployeeState.form_error != "",
                            rx.el.div(
                                rx.icon(
                                    "badge-alert", class_name="h-4 w-4 text-red-500"
                                ),
                                rx.el.p(
                                    EmployeeState.form_error,
                                    class_name="text-sm text-red-600",
                                ),
                                class_name="flex items-center gap-2 mt-4 p-2 bg-red-50 border border-red-200 rounded-md",
                            ),
                            None,
                        ),
                        rx.el.div(
                            rx.el.button(
                                "Cancelar",
                                type="button",
                                on_click=EmployeeState.toggle_form(False),
                                class_name="inline-flex items-center justify-center whitespace-nowrap rounded-md text-sm font-medium transition-colors focus-visible:outline-none focus-visible:ring-1 focus-visible:ring-ring disabled:pointer-events-none disabled:opacity-50 border border-input bg-background shadow-sm hover:bg-accent hover:text-accent-foreground h-9 px-4 py-2",
                            ),
                            rx.el.button(
                                "Salvar",
                                type="submit",
                                class_name="ml-2 inline-flex items-center justify-center whitespace-nowrap rounded-md text-sm font-medium transition-colors focus-visible:outline-none focus-visible:ring-1 focus-visible:ring-ring disabled:pointer-events-none disabled:opacity-50 bg-emerald-600 text-white shadow hover:bg-emerald-700 h-9 px-4 py-2",
                            ),
                            class_name="flex justify-end mt-6",
                        ),
                        on_submit=EmployeeState.submit_form,
                        reset_on_submit=True,
                    ),
                    class_name="bg-white rounded-xl shadow-2xl p-6 w-full max-w-3xl z-50",
                ),
                on_click=EmployeeState.toggle_form(False),
            ),
            class_name="fixed inset-0 bg-black/50 backdrop-blur-sm z-40 flex items-center justify-center",
        ),
    )


def employee_form() -> rx.Component:
    return rx.el.div(
        rx.el.button(
            rx.icon("plus", class_name="mr-2 h-4 w-4"),
            "Novo Funcionário",
            on_click=EmployeeState.open_new_form,
            class_name="inline-flex items-center justify-center whitespace-nowrap rounded-md text-sm font-medium transition-colors focus-visible:outline-none focus-visible:ring-1 focus-visible:ring-ring disabled:pointer-events-none disabled:opacity-50 bg-emerald-600 text-white shadow hover:bg-emerald-700 h-9 px-4 py-2",
        ),
        modal_form(),
    )


def table_header() -> rx.Component:
    headers = ["Nome", "Ocupação", "Instituição", "Telefone", "Ações"]
    return rx.el.thead(
        rx.el.tr(
            rx.foreach(
                headers,
                lambda header: rx.el.th(
                    header,
                    class_name="px-4 py-3 text-left text-sm font-semibold text-gray-700",
                ),
            ),
            class_name="bg-gray-50 border-b",
        )
    )


def table_row(employee: dict) -> rx.Component:
    return rx.el.tr(
        rx.el.td(
            rx.el.div(
                rx.image(
                    src=rx.cond(employee["foto"], employee["foto"], "/placeholder.svg"),
                    class_name="h-10 w-10 rounded-full",
                ),
                rx.el.div(
                    rx.el.p(employee["nome"], class_name="font-medium text-gray-800"),
                    rx.el.p(employee["email"], class_name="text-xs text-gray-500"),
                    class_name="ml-4",
                ),
                class_name="flex items-center",
            ),
            class_name="px-4 py-3 text-sm text-gray-600",
        ),
        rx.el.td(employee["ocupacao"], class_name="px-4 py-3 text-sm text-gray-600"),
        rx.el.td(
            employee["instituicao_nome"], class_name="px-4 py-3 text-sm text-gray-600"
        ),
        rx.el.td(employee["telefone"], class_name="px-4 py-3 text-sm text-gray-600"),
        rx.el.td(
            rx.el.button(
                rx.icon("pencil", class_name="h-4 w-4"),
                on_click=lambda: EmployeeState.open_edit_form(employee["id"]),
                class_name="p-2 text-gray-500 hover:text-emerald-600",
            ),
            rx.el.button(
                rx.icon("trash-2", class_name="h-4 w-4"),
                on_click=lambda: EmployeeState.delete_employee(employee["id"]),
                class_name="p-2 text-gray-500 hover:text-red-600",
            ),
            class_name="px-4 py-3 text-sm",
        ),
        class_name="border-b hover:bg-gray-50",
    )


def pagination_controls() -> rx.Component:
    return rx.el.div(
        rx.el.span(
            EmployeeState.current_page.to_string()
            + " / "
            + EmployeeState.total_pages.to_string(),
            class_name="text-sm text-gray-600",
        ),
        rx.el.div(
            rx.el.button(
                rx.icon("chevron-left", class_name="h-4 w-4"),
                on_click=EmployeeState.prev_page,
                disabled=EmployeeState.current_page <= 1,
                class_name="p-2 rounded-md hover:bg-gray-100 disabled:opacity-50",
            ),
            rx.el.button(
                rx.icon("chevron-right", class_name="h-4 w-4"),
                on_click=EmployeeState.next_page,
                disabled=EmployeeState.current_page >= EmployeeState.total_pages,
                class_name="p-2 rounded-md hover:bg-gray-100 disabled:opacity-50",
            ),
            class_name="flex items-center gap-2",
        ),
        class_name="flex items-center justify-between mt-4",
    )


def employees_content() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.h1("Funcionários", class_name="text-3xl font-bold text-gray-900"),
            rx.el.div(
                rx.el.div(
                    rx.el.input(
                        placeholder="Pesquisar por nome...",
                        on_change=EmployeeState.set_search_query,
                        class_name="block w-full rounded-md border-gray-300 shadow-sm focus:border-emerald-500 focus:ring-emerald-500 sm:text-sm",
                        default_value=EmployeeState.search_query,
                    ),
                    class_name="relative",
                ),
                employee_form(),
                class_name="flex items-center gap-4",
            ),
            class_name="flex items-center justify-between mb-6",
        ),
        rx.el.div(
            rx.el.table(
                table_header(),
                rx.el.tbody(rx.foreach(EmployeeState.paginated_employees, table_row)),
                class_name="w-full table-auto",
            ),
            class_name="bg-white rounded-lg shadow-sm border border-gray-100 overflow-hidden",
        ),
        pagination_controls(),
        class_name="p-4 sm:p-6",
        on_mount=EmployeeState.load_employees,
    )


@template
def employees_page() -> rx.Component:
    return employees_content()