import reflex as rx
from app.states.auth_state import AuthState


def login_page() -> rx.Component:
    return rx.el.main(
        rx.el.div(
            rx.el.div(
                rx.el.a(
                    rx.icon("grip", class_name="h-6 w-6 text-emerald-600"), href="/"
                ),
                rx.el.h2(
                    "Acesse sua conta",
                    class_name="mt-6 text-2xl font-bold tracking-tight text-gray-900",
                ),
                class_name="sm:mx-auto sm:w-full sm:max-w-sm",
            ),
            rx.el.div(
                rx.el.form(
                    rx.el.div(
                        rx.el.label(
                            "Endereço de email",
                            html_for="email",
                            class_name="block text-sm font-medium leading-6 text-gray-900",
                        ),
                        rx.el.div(
                            rx.el.input(
                                id="email",
                                name="email",
                                type="email",
                                placeholder="nome@empresa.com",
                                required=True,
                                class_name="block w-full rounded-md border-0 py-1.5 text-gray-900 shadow-sm ring-1 ring-inset ring-gray-300 placeholder:text-gray-400 focus:ring-2 focus:ring-inset focus:ring-emerald-600 sm:text-sm sm:leading-6",
                            ),
                            class_name="mt-2",
                        ),
                        class_name="space-y-1",
                    ),
                    rx.el.div(
                        rx.el.div(
                            rx.el.label(
                                "Senha",
                                html_for="password",
                                class_name="block text-sm font-medium leading-6 text-gray-900",
                            ),
                            class_name="flex items-center justify-between",
                        ),
                        rx.el.div(
                            rx.el.input(
                                id="password",
                                name="password",
                                type="password",
                                placeholder="••••••••",
                                required=True,
                                class_name="block w-full rounded-md border-0 py-1.5 text-gray-900 shadow-sm ring-1 ring-inset ring-gray-300 placeholder:text-gray-400 focus:ring-2 focus:ring-inset focus:ring-emerald-600 sm:text-sm sm:leading-6",
                            ),
                            class_name="mt-2",
                        ),
                        class_name="mt-4 space-y-1",
                    ),
                    rx.cond(
                        AuthState.error_message != "",
                        rx.el.div(
                            rx.icon("shield-alert", class_name="h-4 w-4 text-red-500"),
                            rx.el.p(
                                AuthState.error_message,
                                class_name="text-sm text-red-600",
                            ),
                            class_name="flex items-center gap-2 mt-4 p-2 bg-red-50 border border-red-200 rounded-md",
                        ),
                    ),
                    rx.el.div(
                        rx.el.button(
                            rx.cond(
                                AuthState.is_loading,
                                rx.spinner(class_name="h-5 w-5 border-t-emerald-500"),
                                rx.el.span("Entrar"),
                            ),
                            type="submit",
                            disabled=AuthState.is_loading,
                            class_name="flex w-full justify-center rounded-md bg-emerald-600 px-3 py-1.5 text-sm font-semibold leading-6 text-white shadow-sm hover:bg-emerald-500 focus-visible:outline focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-emerald-600",
                        ),
                        class_name="mt-6",
                    ),
                    on_submit=AuthState.on_submit,
                    reset_on_submit=False,
                    class_name="space-y-6",
                ),
                class_name="mt-10 sm:mx-auto sm:w-full sm:max-w-sm",
            ),
            class_name="flex min-h-full flex-1 flex-col justify-center px-6 py-12 lg:px-8",
        ),
        class_name="font-['Raleway'] bg-gray-50",
    )