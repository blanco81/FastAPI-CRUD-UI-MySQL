import reflex as rx
from app.components.template import template
from app.states.recluso_state import ReclusoState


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
            on_change=getattr(ReclusoState, f"set_form_{name}"),
            type=type,
            class_name="mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-emerald-500 focus:ring-emerald-500 sm:text-sm",
        ),
        class_name="col-span-1",
    )


def form_select(
    label: str, name: str, value: rx.Var, options: list[dict[str, str]]
) -> rx.Component:
    return rx.el.div(
        rx.el.label(
            label, html_for=name, class_name="block text-sm font-medium text-gray-700"
        ),
        rx.el.select(
            rx.foreach(
                options, lambda opt: rx.el.option(opt["label"], value=opt["value"])
            ),
            id=name,
            name=name,
            value=value,
            on_change=getattr(ReclusoState, f"set_form_{name}"),
            class_name="mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-emerald-500 focus:ring-emerald-500 sm:text-sm",
        ),
        class_name="col-span-1",
    )


def form_textarea(
    label: str, placeholder: str, name: str, value: rx.Var
) -> rx.Component:
    return rx.el.div(
        rx.el.label(
            label, html_for=name, class_name="block text-sm font-medium text-gray-700"
        ),
        rx.el.textarea(
            id=name,
            name=name,
            placeholder=placeholder,
            default_value=value,
            on_change=getattr(ReclusoState, f"set_form_{name}"),
            class_name="mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-emerald-500 focus:ring-emerald-500 sm:text-sm",
            rows=3,
        ),
        class_name="col-span-2",
    )


def form_checkbox(label: str, name: str, value: rx.Var) -> rx.Component:
    return rx.el.div(
        rx.el.label(
            rx.el.input(
                type="checkbox",
                name=name,
                checked=value,
                on_change=getattr(ReclusoState, f"set_form_{name}"),
                class_name="h-4 w-4 rounded border-gray-300 text-emerald-600 focus:ring-emerald-500",
            ),
            rx.el.span(label, class_name="ml-2 text-sm text-gray-700"),
            class_name="flex items-center",
        ),
        class_name="col-span-1 flex items-end pb-1",
    )


def modal_form() -> rx.Component:
    instituicao_options = rx.foreach(
        ReclusoState.instituicoes,
        lambda inst: rx.el.option(inst["nome"], value=inst["id"]),
    )
    regime_options = [
        {"label": "Fechado", "value": "fechado"},
        {"label": "Semi-Aberto", "value": "semi-aberto"},
        {"label": "Aberto", "value": "aberto"},
    ]
    return rx.cond(
        ReclusoState.is_form_open,
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    rx.el.form(
                        rx.el.h2(
                            rx.cond(
                                ReclusoState.editing_id,
                                "Editar Recluso",
                                "Novo Recluso",
                            ),
                            class_name="text-lg font-semibold mb-4",
                        ),
                        rx.el.div(
                            form_field(
                                "Nome Completo",
                                "Nome do recluso",
                                "nome",
                                ReclusoState.form_nome,
                            ),
                            form_field(
                                "CPF", "000.000.000-00", "cpf", ReclusoState.form_cpf
                            ),
                            form_field(
                                "Data de Nascimento",
                                "",
                                "data_nascimento",
                                ReclusoState.form_data_nascimento,
                                type="date",
                            ),
                            form_field(
                                "Município de Origem",
                                "",
                                "municipio_origem",
                                ReclusoState.form_municipio_origem,
                            ),
                            form_field(
                                "Província de Origem",
                                "",
                                "provincia_origem",
                                ReclusoState.form_provincia_origem,
                            ),
                            form_field(
                                "Cela Alocação",
                                "",
                                "cela_alocacao",
                                ReclusoState.form_cela_alocacao,
                            ),
                            form_field(
                                "Tipo de Crime",
                                "",
                                "tipo_crime",
                                ReclusoState.form_tipo_crime,
                            ),
                            form_select(
                                "Tipo de Regime",
                                "tipo_regime",
                                ReclusoState.form_tipo_regime,
                                regime_options,
                            ),
                            form_checkbox(
                                "Reincidente",
                                "reincidente",
                                ReclusoState.form_reincidente,
                            ),
                            form_field(
                                "Data de Entrada",
                                "",
                                "data_entrada",
                                ReclusoState.form_data_entrada,
                                type="date",
                            ),
                            form_field(
                                "Data Saída Prevista",
                                "",
                                "data_saida_prevista",
                                ReclusoState.form_data_saida_prevista,
                                type="date",
                            ),
                            rx.el.div(
                                rx.el.label(
                                    "Instituição",
                                    html_for="instituicao_id",
                                    class_name="block text-sm font-medium text-gray-700",
                                ),
                                rx.el.select(
                                    instituicao_options,
                                    id="instituicao_id",
                                    name="instituicao_id",
                                    value=ReclusoState.form_instituicao_id,
                                    on_change=ReclusoState.set_form_instituicao_id,
                                    class_name="mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-emerald-500 focus:ring-emerald-500 sm:text-sm",
                                ),
                                class_name="col-span-1",
                            ),
                            form_textarea(
                                "Observações",
                                "Qualquer observação relevante...",
                                "observacoes",
                                ReclusoState.form_observacoes,
                            ),
                            class_name="grid grid-cols-2 gap-4",
                        ),
                        rx.cond(
                            ReclusoState.form_error != "",
                            rx.el.div(
                                rx.icon(
                                    "badge-alert", class_name="h-4 w-4 text-red-500"
                                ),
                                rx.el.p(
                                    ReclusoState.form_error,
                                    class_name="text-sm text-red-600",
                                ),
                                class_name="flex items-center gap-2 mt-4 p-2 bg-red-50 border border-red-200 rounded-md",
                            ),
                        ),
                        rx.el.div(
                            rx.el.button(
                                "Cancelar",
                                type="button",
                                on_click=ReclusoState.toggle_form(False),
                                class_name="inline-flex items-center justify-center whitespace-nowrap rounded-md text-sm font-medium transition-colors focus-visible:outline-none focus-visible:ring-1 focus-visible:ring-ring disabled:pointer-events-none disabled:opacity-50 border border-input bg-background shadow-sm hover:bg-accent hover:text-accent-foreground h-9 px-4 py-2",
                            ),
                            rx.el.button(
                                "Salvar",
                                type="submit",
                                class_name="ml-2 inline-flex items-center justify-center whitespace-nowrap rounded-md text-sm font-medium transition-colors focus-visible:outline-none focus-visible:ring-1 focus-visible:ring-ring disabled:pointer-events-none disabled:opacity-50 bg-emerald-600 text-white shadow hover:bg-emerald-700 h-9 px-4 py-2",
                            ),
                            class_name="flex justify-end mt-6",
                        ),
                        on_submit=ReclusoState.submit_form,
                        reset_on_submit=True,
                    ),
                    class_name="bg-white rounded-xl shadow-2xl p-6 w-full max-w-4xl max-h-[90vh] overflow-y-auto z-50",
                ),
                on_click=ReclusoState.toggle_form(False),
                class_name="p-4",
            ),
            class_name="fixed inset-0 bg-black/50 backdrop-blur-sm z-40 flex items-center justify-center",
        ),
    )


def table_header() -> rx.Component:
    headers = ["Nome", "CPF", "Crime", "Regime", "Instituição", "Entrada", "Ações"]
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


def regime_badge(regime: str) -> rx.Component:
    color_class = rx.match(
        regime,
        ("fechado", "bg-red-100 text-red-800"),
        ("semi-aberto", "bg-yellow-100 text-yellow-800"),
        ("aberto", "bg-green-100 text-green-800"),
        "bg-gray-100 text-gray-800",
    )
    return rx.el.span(
        regime.capitalize(),
        class_name=f"px-2 inline-flex text-xs leading-5 font-semibold rounded-full {color_class}",
    )


def table_row(recluso: dict) -> rx.Component:
    return rx.el.tr(
        rx.el.td(
            rx.el.div(
                rx.image(
                    src=rx.cond(recluso["foto"], recluso["foto"], "/placeholder.svg"),
                    class_name="h-10 w-10 rounded-full",
                ),
                rx.el.div(
                    rx.el.p(recluso["nome"], class_name="font-medium text-gray-800"),
                    class_name="ml-4",
                ),
                class_name="flex items-center",
            ),
            class_name="px-4 py-3 text-sm text-gray-600",
        ),
        rx.el.td(recluso["cpf"], class_name="px-4 py-3 text-sm text-gray-600"),
        rx.el.td(recluso["tipo_crime"], class_name="px-4 py-3 text-sm text-gray-600"),
        rx.el.td(regime_badge(recluso["tipo_regime"]), class_name="px-4 py-3 text-sm"),
        rx.el.td(
            recluso["instituicao_nome"], class_name="px-4 py-3 text-sm text-gray-600"
        ),
        rx.el.td(recluso["data_entrada"], class_name="px-4 py-3 text-sm text-gray-600"),
        rx.el.td(
            rx.el.button(
                rx.icon("pencil", class_name="h-4 w-4"),
                on_click=lambda: ReclusoState.open_edit_form(recluso["id"]),
                class_name="p-2 text-gray-500 hover:text-emerald-600",
            ),
            rx.el.button(
                rx.icon("trash-2", class_name="h-4 w-4"),
                on_click=lambda: ReclusoState.delete_recluso(recluso["id"]),
                class_name="p-2 text-gray-500 hover:text-red-600",
            ),
            class_name="px-4 py-3 text-sm",
        ),
        class_name="border-b hover:bg-gray-50",
    )


def pagination_controls() -> rx.Component:
    return rx.el.div(
        rx.el.span(
            ReclusoState.current_page.to_string()
            + " / "
            + ReclusoState.total_pages.to_string(),
            class_name="text-sm text-gray-600",
        ),
        rx.el.div(
            rx.el.button(
                rx.icon("chevron-left", class_name="h-4 w-4"),
                on_click=ReclusoState.prev_page,
                disabled=ReclusoState.current_page <= 1,
                class_name="p-2 rounded-md hover:bg-gray-100 disabled:opacity-50",
            ),
            rx.el.button(
                rx.icon("chevron-right", class_name="h-4 w-4"),
                on_click=ReclusoState.next_page,
                disabled=ReclusoState.current_page >= ReclusoState.total_pages,
                class_name="p-2 rounded-md hover:bg-gray-100 disabled:opacity-50",
            ),
            class_name="flex items-center gap-2",
        ),
        class_name="flex items-center justify-between mt-4",
    )


def reclusos_content() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.h1("Reclusos", class_name="text-3xl font-bold text-gray-900"),
            rx.el.button(
                rx.icon("plus", class_name="mr-2 h-4 w-4"),
                "Novo Recluso",
                on_click=ReclusoState.open_new_form,
                class_name="inline-flex items-center justify-center whitespace-nowrap rounded-md text-sm font-medium transition-colors focus-visible:outline-none focus-visible:ring-1 focus-visible:ring-ring disabled:pointer-events-none disabled:opacity-50 bg-emerald-600 text-white shadow hover:bg-emerald-700 h-9 px-4 py-2",
            ),
            class_name="flex items-center justify-between mb-6",
        ),
        rx.el.div(
            rx.el.div(
                rx.el.input(
                    placeholder="Pesquisar por nome...",
                    on_change=ReclusoState.set_search_query,
                    class_name="block w-full max-w-sm rounded-md border-gray-300 shadow-sm focus:border-emerald-500 focus:ring-emerald-500 sm:text-sm",
                    default_value=ReclusoState.search_query,
                ),
                class_name="relative",
            ),
            rx.el.select(
                rx.el.option("Todos Regimes", value="todos"),
                rx.el.option("Fechado", value="fechado"),
                rx.el.option("Semi-Aberto", value="semi-aberto"),
                rx.el.option("Aberto", value="aberto"),
                on_change=ReclusoState.set_filter_regime,
                value=ReclusoState.filter_regime,
                class_name="block w-full max-w-xs rounded-md border-gray-300 shadow-sm focus:border-emerald-500 focus:ring-emerald-500 sm:text-sm",
            ),
            class_name="flex items-center gap-4 mb-4",
        ),
        rx.el.div(
            rx.el.table(
                table_header(),
                rx.el.tbody(rx.foreach(ReclusoState.paginated_reclusos, table_row)),
                class_name="w-full table-auto",
            ),
            class_name="bg-white rounded-lg shadow-sm border border-gray-100 overflow-hidden",
        ),
        pagination_controls(),
        modal_form(),
        class_name="p-4 sm:p-6",
        on_mount=ReclusoState.load_reclusos,
    )


@template
def reclusos_page() -> rx.Component:
    return reclusos_content()