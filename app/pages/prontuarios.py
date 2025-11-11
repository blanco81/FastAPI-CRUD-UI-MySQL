import reflex as rx
from app.components.template import template
from app.states.prontuario_state import ProntuarioState


def form_field(
    label: str, name: str, value: rx.Var, type: str = "text"
) -> rx.Component:
    return rx.el.div(
        rx.el.label(
            label, html_for=name, class_name="block text-sm font-medium text-gray-700"
        ),
        rx.el.input(
            id=name,
            name=name,
            default_value=value,
            type=type,
            on_change=getattr(ProntuarioState, f"set_form_{name}"),
            class_name="mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-emerald-500 focus:ring-emerald-500 sm:text-sm",
        ),
        class_name="col-span-1",
    )


def form_textarea(label: str, name: str, value: rx.Var) -> rx.Component:
    return rx.el.div(
        rx.el.label(
            label, html_for=name, class_name="block text-sm font-medium text-gray-700"
        ),
        rx.el.textarea(
            id=name,
            name=name,
            default_value=value,
            rows=3,
            on_change=getattr(ProntuarioState, f"set_form_{name}"),
            class_name="mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-emerald-500 focus:ring-emerald-500 sm:text-sm",
        ),
        class_name="col-span-2",
    )


def form_select_recluso(label: str, name: str, value: rx.Var) -> rx.Component:
    return rx.el.div(
        rx.el.label(
            label, html_for=name, class_name="block text-sm font-medium text-gray-700"
        ),
        rx.el.select(
            rx.foreach(
                ProntuarioState.reclusos,
                lambda recluso: rx.el.option(recluso["nome"], value=recluso["id"]),
            ),
            id=name,
            name=name,
            value=value,
            on_change=getattr(ProntuarioState, f"set_form_{name}"),
            disabled=ProntuarioState.editing_id.is_not_none(),
            class_name="mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-emerald-500 focus:ring-emerald-500 sm:text-sm disabled:bg-gray-100",
        ),
        class_name="col-span-2",
    )


def modal_form() -> rx.Component:
    return rx.cond(
        ProntuarioState.is_form_open,
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    rx.el.form(
                        rx.el.h2(
                            rx.cond(
                                ProntuarioState.editing_id,
                                "Editar Prontuário",
                                "Novo Prontuário",
                            ),
                            class_name="text-lg font-semibold mb-4",
                        ),
                        rx.el.div(
                            form_select_recluso(
                                "Recluso", "recluso_id", ProntuarioState.form_recluso_id
                            ),
                            form_field(
                                "Tipo Sanguíneo",
                                "tipo_sanguineo",
                                ProntuarioState.form_tipo_sanguineo,
                            ),
                            form_textarea(
                                "Alergias", "alergias", ProntuarioState.form_alergias
                            ),
                            form_textarea(
                                "Medicação Contínua",
                                "medicacao_continua",
                                ProntuarioState.form_medicacao_continua,
                            ),
                            form_textarea(
                                "Condições Prévias",
                                "condicoes_previas",
                                ProntuarioState.form_condicoes_previas,
                            ),
                            class_name="grid grid-cols-2 gap-4",
                        ),
                        rx.cond(
                            ProntuarioState.form_error != "",
                            rx.el.div(
                                rx.icon(
                                    "badge-alert", class_name="h-4 w-4 text-red-500"
                                ),
                                rx.el.p(
                                    ProntuarioState.form_error,
                                    class_name="text-sm text-red-600",
                                ),
                                class_name="flex items-center gap-2 mt-4 p-2 bg-red-50 border border-red-200 rounded-md",
                            ),
                        ),
                        rx.el.div(
                            rx.el.button(
                                "Cancelar",
                                type="button",
                                on_click=ProntuarioState.toggle_form(False),
                                class_name="px-4 py-2 border rounded-md text-sm font-medium",
                            ),
                            rx.el.button(
                                "Salvar",
                                type="submit",
                                class_name="ml-2 px-4 py-2 bg-emerald-600 text-white rounded-md text-sm font-medium hover:bg-emerald-700",
                            ),
                            class_name="flex justify-end mt-6",
                        ),
                        on_submit=ProntuarioState.submit_form,
                        reset_on_submit=True,
                    ),
                    class_name="bg-white rounded-xl shadow-2xl p-6 w-full max-w-3xl z-50",
                ),
                on_click=ProntuarioState.toggle_form(False),
                class_name="p-4",
            ),
            class_name="fixed inset-0 bg-black/50 backdrop-blur-sm z-40 flex items-center justify-center",
        ),
    )


def table_header() -> rx.Component:
    headers = ["Recluso", "Tipo Sanguíneo", "Alergias", "Medicação Contínua", "Ações"]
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


def table_row(prontuario: dict) -> rx.Component:
    return rx.el.tr(
        rx.el.td(
            prontuario["recluso_nome"], class_name="px-4 py-3 text-sm text-gray-600"
        ),
        rx.el.td(
            prontuario["tipo_sanguineo"], class_name="px-4 py-3 text-sm text-gray-600"
        ),
        rx.el.td(
            prontuario["alergias"],
            class_name="px-4 py-3 text-sm text-gray-600 max-w-xs truncate",
        ),
        rx.el.td(
            prontuario["medicacao_continua"],
            class_name="px-4 py-3 text-sm text-gray-600 max-w-xs truncate",
        ),
        rx.el.td(
            rx.el.button(
                rx.icon("pencil", class_name="h-4 w-4"),
                on_click=lambda: ProntuarioState.open_edit_form(prontuario["id"]),
                class_name="p-2 text-gray-500 hover:text-emerald-600",
            ),
            rx.el.button(
                rx.icon("trash-2", class_name="h-4 w-4"),
                on_click=lambda: ProntuarioState.delete_prontuario(prontuario["id"]),
                class_name="p-2 text-gray-500 hover:text-red-600",
            ),
            class_name="px-4 py-3 text-sm",
        ),
        class_name="border-b hover:bg-gray-50",
    )


def pagination_controls() -> rx.Component:
    return rx.el.div(
        rx.el.span(
            ProntuarioState.current_page.to_string()
            + " / "
            + ProntuarioState.total_pages.to_string(),
            class_name="text-sm text-gray-600",
        ),
        rx.el.div(
            rx.el.button(
                rx.icon("chevron-left", class_name="h-4 w-4"),
                on_click=ProntuarioState.prev_page,
                disabled=ProntuarioState.current_page <= 1,
                class_name="p-2 rounded-md hover:bg-gray-100 disabled:opacity-50",
            ),
            rx.el.button(
                rx.icon("chevron-right", class_name="h-4 w-4"),
                on_click=ProntuarioState.next_page,
                disabled=ProntuarioState.current_page >= ProntuarioState.total_pages,
                class_name="p-2 rounded-md hover:bg-gray-100 disabled:opacity-50",
            ),
            class_name="flex items-center gap-2",
        ),
        class_name="flex items-center justify-between mt-4",
    )


def prontuarios_content() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.h1(
                "Prontuários de Saúde", class_name="text-3xl font-bold text-gray-900"
            ),
            rx.el.button(
                rx.icon("plus", class_name="mr-2 h-4 w-4"),
                "Novo Prontuário",
                on_click=ProntuarioState.open_new_form,
                class_name="inline-flex items-center justify-center whitespace-nowrap rounded-md text-sm font-medium bg-emerald-600 text-white shadow hover:bg-emerald-700 h-9 px-4 py-2",
            ),
            class_name="flex items-center justify-between mb-6",
        ),
        rx.el.div(
            rx.el.input(
                placeholder="Pesquisar por recluso...",
                on_change=ProntuarioState.set_search_query,
                class_name="block w-full max-w-sm rounded-md border-gray-300 shadow-sm focus:border-emerald-500 focus:ring-emerald-500 sm:text-sm",
                default_value=ProntuarioState.search_query,
            ),
            class_name="mb-4",
        ),
        rx.el.div(
            rx.el.table(
                table_header(),
                rx.el.tbody(
                    rx.foreach(ProntuarioState.paginated_prontuarios, table_row)
                ),
                class_name="w-full table-auto",
            ),
            class_name="bg-white rounded-lg shadow-sm border border-gray-100 overflow-hidden",
        ),
        pagination_controls(),
        modal_form(),
        class_name="p-4 sm:p-6",
        on_mount=ProntuarioState.load_prontuarios,
    )


@template
def prontuarios_page() -> rx.Component:
    return prontuarios_content()