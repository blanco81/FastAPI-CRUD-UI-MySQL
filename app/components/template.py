import reflex as rx
from typing import Callable
from app.components.sidebar import sidebar
from app.states.auth_state import AuthState


def template(page: Callable[[], rx.Component]) -> rx.Component:
    def templated_page() -> rx.Component:
        return rx.el.div(
            sidebar(),
            rx.el.div(
                rx.el.header(
                    class_name="flex h-14 lg:h-[60px] items-center gap-4 border-b bg-gray-100/40 px-6"
                ),
                rx.el.main(
                    page(),
                    class_name="flex-1 p-4 sm:px-6 sm:py-0 font-['Raleway'] bg-gray-50",
                ),
                class_name="flex flex-col flex-1",
            ),
            class_name="grid min-h-screen w-full lg:grid-cols-[280px_1fr]",
            on_mount=AuthState.check_login,
        )

    return templated_page