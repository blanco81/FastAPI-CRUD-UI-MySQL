import reflex as rx
from app.pages.login import login_page
from app.pages.dashboard import dashboard
from app.pages.instituicoes import instituicoes_page
from app.pages.employees import employees_page
from app.pages.reclusos import reclusos_page
from app.pages.visitas import visitas_page
from app.pages.prontuarios import prontuarios_page
import reflex as rx
from app.pages.login import login_page
from app.pages.dashboard import dashboard
from app.pages.instituicoes import instituicoes_page
from app.pages.employees import employees_page
from app.pages.reclusos import reclusos_page
from app.pages.visitas import visitas_page
from app.pages.prontuarios import prontuarios_page
from app.pages.atendimentos import atendimentos_page
from app.pages.saude import saude_page
from app.pages.logs import logs_page
from app.pages.usuarios import usuarios_page

app = rx.App(
    theme=rx.theme(appearance="light"),
    head_components=[
        rx.el.link(rel="preconnect", href="https://fonts.googleapis.com"),
        rx.el.link(rel="preconnect", href="https://fonts.gstatic.com", cross_origin=""),
        rx.el.link(
            href="https://fonts.googleapis.com/css2?family=Raleway:wght@400;500;600;700&display=swap",
            rel="stylesheet",
        ),
    ],
)
app.add_page(login_page, route="/")
app.add_page(dashboard, route="/dashboard")
app.add_page(instituicoes_page, route="/institutions")
app.add_page(employees_page, route="/employees")
app.add_page(reclusos_page, route="/inmates")
app.add_page(visitas_page, route="/visits")
app.add_page(prontuarios_page, route="/health-records")
app.add_page(atendimentos_page, route="/medical-care")
app.add_page(saude_page, route="/health")
app.add_page(usuarios_page, route="/users")
app.add_page(logs_page, route="/logs")