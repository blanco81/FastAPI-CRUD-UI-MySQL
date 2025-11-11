import reflex as rx
from app.components.template import template
from app.states.saude_state import SaudeState


def saude_content() -> rx.Component:
    return rx.el.div(
        rx.el.h1("Saúde", class_name="text-3xl font-bold text-gray-900 mb-6"),
        rx.el.p("Página de saúde em desenvolvimento.", class_name="text-gray-600"),
        class_name="p-4 sm:p-6",
    )


@template
def saude_page() -> rx.Component:
    return saude_content()