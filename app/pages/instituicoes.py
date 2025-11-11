import reflex as rx
from app.components.template import template
from app.states.instituicao_state import InstituicaoState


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
            on_change=getattr(InstituicaoState, f"set_form_{name}"),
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
            on_change=getattr(InstituicaoState, f"set_form_{name}"),
            class_name="mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-emerald-500 focus:ring-emerald-500 sm:text-sm",
        ),
        class_name="col-span-1",
    )


def modal_form() -> rx.Component:
    return rx.cond(
        InstituicaoState.is_form_open,
        rx.el.div(
            rx.el.div(
                rx.el.form(
                    rx.el.h2(
                        rx.cond(
                            InstituicaoState.editing_id,
                            "Editar Instituição",
                            "Nova Instituição",
                        ),
                        class_name="text-lg font-semibold mb-4",
                    ),
                    rx.el.div(
                        form_field(
                            "Nome",
                            "Nome da instituição",
                            "nome",
                            InstituicaoState.form_nome,
                        ),
                        form_field(
                            "Endereço",
                            "Endereço completo",
                            "endereco",
                            InstituicaoState.form_endereco,
                        ),
                        form_select(
                            "Tipo",
                            "tipo",
                            InstituicaoState.form_tipo,
                            ["Estadual", "Federal"],
                        ),
                        form_field(
                            "Capacidade",
                            "Nº de vagas",
                            "capacidade",
                            InstituicaoState.form_capacidade,
                            type="number",
                        ),
                        form_select(
                            "Nível de Segurança",
                            "nivel_seguranca",
                            InstituicaoState.form_nivel_seguranca,
                            ["Mínima", "Média", "Máxima"],
                        ),
                        class_name="grid grid-cols-2 gap-4",
                    ),
                    rx.cond(
                        InstituicaoState.form_error != "",
                        rx.el.div(
                            rx.icon("badge_alert", class_name="h-4 w-4 text-red-500"),
                            rx.el.p(
                                InstituicaoState.form_error,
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
                            on_click=InstituicaoState.toggle_form(False),
                            class_name="inline-flex items-center justify-center whitespace-nowrap rounded-md text-sm font-medium transition-colors focus-visible:outline-none focus-visible:ring-1 focus-visible:ring-ring disabled:pointer-events-none disabled:opacity-50 border border-input bg-background shadow-sm hover:bg-accent hover:text-accent-foreground h-9 px-4 py-2",
                        ),
                        rx.el.button(
                            "Salvar",
                            type="submit",
                            class_name="ml-2 inline-flex items-center justify-center whitespace-nowrap rounded-md text-sm font-medium transition-colors focus-visible:outline-none focus-visible:ring-1 focus-visible:ring-ring disabled:pointer-events-none disabled:opacity-50 bg-emerald-600 text-white shadow hover:bg-emerald-700 h-9 px-4 py-2",
                        ),
                        class_name="flex justify-end mt-6",
                    ),
                    on_submit=InstituicaoState.submit_form,
                    reset_on_submit=True,
                ),
                class_name="bg-white rounded-xl shadow-2xl p-6 w-full max-w-2xl z-50",
            ),
            class_name="fixed inset-0 bg-black/50 backdrop-blur-sm z-40 flex items-center justify-center",
            on_click=InstituicaoState.toggle_form(False),
        ),
    )


def instituicao_form() -> rx.Component:
    return rx.el.div(
        rx.el.button(
            rx.icon("plus", class_name="mr-2 h-4 w-4"),
            "Nova Instituição",
            on_click=InstituicaoState.open_new_form,
            class_name="inline-flex items-center justify-center whitespace-nowrap rounded-md text-sm font-medium transition-colors focus-visible:outline-none focus-visible:ring-1 focus-visible:ring-ring disabled:pointer-events-none disabled:opacity-50 bg-emerald-600 text-white shadow hover:bg-emerald-700 h-9 px-4 py-2",
        ),
        modal_form(),
    )


def table_header() -> rx.Component:
    headers = ["Nome", "Tipo", "Capacidade", "Nível Segurança", "Ações"]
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


def table_row(instituicao: dict) -> rx.Component:
    return rx.el.tr(
        rx.el.td(instituicao["nome"], class_name="px-4 py-3 text-sm text-gray-600"),
        rx.el.td(
            instituicao["tipo"], class_name="px-4 py-3 text-sm text-gray-600 capitalize"
        ),
        rx.el.td(
            instituicao["capacidade"], class_name="px-4 py-3 text-sm text-gray-600"
        ),
        rx.el.td(
            instituicao["nivel_seguranca"],
            class_name="px-4 py-3 text-sm text-gray-600 capitalize",
        ),
        rx.el.td(
            rx.el.button(
                rx.icon("pencil", class_name="h-4 w-4"),
                on_click=lambda: InstituicaoState.open_edit_form(instituicao["id"]),
                class_name="p-2 text-gray-500 hover:text-emerald-600",
            ),
            rx.el.button(
                rx.icon("trash-2", class_name="h-4 w-4"),
                on_click=lambda: InstituicaoState.delete_instituicao(instituicao["id"]),
                class_name="p-2 text-gray-500 hover:text-red-600",
            ),
            class_name="px-4 py-3 text-sm",
        ),
        class_name="border-b hover:bg-gray-50",
    )


def pagination_controls() -> rx.Component:
    return rx.el.div(
        rx.el.span(
            InstituicaoState.current_page.to_string()
            + " / "
            + InstituicaoState.total_pages.to_string(),
            class_name="text-sm text-gray-600",
        ),
        rx.el.div(
            rx.el.button(
                rx.icon("chevron-left", class_name="h-4 w-4"),
                on_click=InstituicaoState.prev_page,
                disabled=InstituicaoState.current_page <= 1,
                class_name="p-2 rounded-md hover:bg-gray-100 disabled:opacity-50",
            ),
            rx.el.button(
                rx.icon("chevron-right", class_name="h-4 w-4"),
                on_click=InstituicaoState.next_page,
                disabled=InstituicaoState.current_page >= InstituicaoState.total_pages,
                class_name="p-2 rounded-md hover:bg-gray-100 disabled:opacity-50",
            ),
            class_name="flex items-center gap-2",
        ),
        class_name="flex items-center justify-between mt-4",
    )


def instituicoes_content() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.h1("Instituições", class_name="text-3xl font-bold text-gray-900"),
            rx.el.div(
                rx.el.div(
                    rx.el.input(
                        placeholder="Pesquisar por nome...",
                        on_change=InstituicaoState.set_search_query,
                        class_name="block w-full rounded-md border-gray-300 shadow-sm focus:border-emerald-500 focus:ring-emerald-500 sm:text-sm",
                        default_value=InstituicaoState.search_query,
                    ),
                    class_name="relative",
                ),
                instituicao_form(),
                class_name="flex items-center gap-4",
            ),
            class_name="flex items-center justify-between mb-6",
        ),
        rx.el.div(
            rx.el.table(
                table_header(),
                rx.el.tbody(
                    rx.foreach(InstituicaoState.paginated_instituicoes, table_row)
                ),
                class_name="w-full table-auto",
            ),
            class_name="bg-white rounded-lg shadow-sm border border-gray-100 overflow-hidden",
        ),
        pagination_controls(),
        class_name="p-4 sm:p-6",
        on_mount=InstituicaoState.load_instituicoes,
    )


@template
def instituicoes_page() -> rx.Component:
    return instituicoes_content()