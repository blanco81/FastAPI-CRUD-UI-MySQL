import reflex as rx
from app.components.template import template
from app.states.dashboard_state import DashboardState


def stat_card(icon: str, text: str, value: rx.Var[int]) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.icon(icon, class_name="h-6 w-6 text-gray-500"),
            class_name="p-3 bg-gray-100 rounded-md",
        ),
        rx.el.div(
            rx.el.h3(text, class_name="text-sm font-medium text-gray-600"),
            rx.el.p(value, class_name="text-2xl font-bold text-gray-900"),
        ),
        class_name="flex items-center gap-4 p-4 bg-white rounded-lg shadow-sm border border-gray-100",
    )


def chart_container(title: str, chart: rx.Component) -> rx.Component:
    return rx.el.div(
        rx.el.h3(title, class_name="text-lg font-semibold text-gray-800 mb-4"),
        chart,
        class_name="p-6 bg-white rounded-lg shadow-sm border border-gray-100",
    )


def area_chart_reclusos() -> rx.Component:
    return rx.recharts.area_chart(
        rx.recharts.cartesian_grid(
            stroke_dasharray="3 3", horizontal=True, vertical=False
        ),
        rx.recharts.graphing_tooltip(cursor=False),
        rx.recharts.x_axis(data_key="name", tick_line=False, axis_line=False),
        rx.recharts.y_axis(tick_line=False, axis_line=False),
        rx.recharts.area(
            data_key="reclusos",
            type_="natural",
            fill="#34d399",
            stroke="#059669",
            fill_opacity=0.4,
        ),
        data=DashboardState.reclusos_por_instituicao,
        height=300,
        width="100%",
    )


def bar_chart_niveis_seguranca() -> rx.Component:
    return rx.recharts.bar_chart(
        rx.recharts.cartesian_grid(
            stroke_dasharray="3 3", horizontal=True, vertical=False
        ),
        rx.recharts.graphing_tooltip(cursor=False),
        rx.recharts.x_axis(data_key="name", tick_line=False, axis_line=False),
        rx.recharts.y_axis(tick_line=False, axis_line=False),
        rx.recharts.bar(data_key="value", radius=[4, 4, 0, 0], fill="#fbbf24"),
        data=DashboardState.niveis_seguranca,
        height=300,
        width="100%",
    )


def pie_chart_regimes() -> rx.Component:
    return rx.recharts.pie_chart(
        rx.recharts.graphing_tooltip(),
        rx.recharts.pie(
            data=DashboardState.regimes_pena,
            data_key="value",
            name_key="name",
            cx="50%",
            cy="50%",
            outer_radius=100,
            fill="#8884d8",
            stroke="#fff",
            stroke_width=2,
        ),
        height=300,
        width="100%",
    )


def dashboard_content() -> rx.Component:
    return rx.el.div(
        rx.el.h1("Dashboard", class_name="text-3xl font-bold text-gray-900 mb-6"),
        rx.el.div(
            stat_card("users", "Total Reclusos", DashboardState.total_reclusos),
            stat_card(
                "building-2", "Total Instituições", DashboardState.total_instituicoes
            ),
            stat_card(
                "user-cog", "Total Funcionários", DashboardState.total_funcionarios
            ),
            stat_card("calendar-heart", "Total Visitas", DashboardState.total_visitas),
            class_name="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mb-8",
        ),
        rx.el.div(
            chart_container(
                "Distribuição de Reclusos por Instituição", area_chart_reclusos()
            ),
            chart_container("Níveis de Segurança", bar_chart_niveis_seguranca()),
            class_name="grid grid-cols-1 lg:grid-cols-2 gap-8 mb-8",
        ),
        rx.el.div(
            chart_container("Regimes de Pena", pie_chart_regimes()), class_name="mb-8"
        ),
        class_name="p-4 sm:p-6",
        on_mount=DashboardState.load_dashboard_data,
    )


@template
def dashboard() -> rx.Component:
    return dashboard_content()