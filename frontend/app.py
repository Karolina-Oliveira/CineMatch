"""
CineMatch Frontend - Flask Application

This module implements the Flask web application that serves as the
frontend for the CineMatch system. It communicates exclusively with
the FastAPI backend via HTTP.
"""

import os
import requests
from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY", "cinematch-secret-key")

API_URL = os.getenv("API_URL", "http://localhost:8000")
DEFAULT_USER_ID = 1


def api_get(path: str, params: dict | None = None):
    """Make a GET request to the API."""
    try:
        resp = requests.get(f"{API_URL}{path}", params=params, timeout=10)
        if resp.status_code == 200:
            return resp.json()
        return None
    except requests.RequestException:
        return None


def api_post(path: str, json_data: dict | None = None):
    """Make a POST request to the API."""
    try:
        resp = requests.post(f"{API_URL}{path}", json=json_data, timeout=10)
        return resp
    except requests.RequestException as e:
        return None


def api_put(path: str, json_data: dict | None = None):
    """Make a PUT request to the API."""
    try:
        resp = requests.put(f"{API_URL}{path}", json=json_data, timeout=10)
        return resp
    except requests.RequestException:
        return None


def api_delete(path: str):
    """Make a DELETE request to the API."""
    try:
        resp = requests.delete(f"{API_URL}{path}", timeout=10)
        return resp
    except requests.RequestException:
        return None


@app.route("/")
def index():
    """Home page - list medias with search and filters."""
    titulo = request.args.get("titulo", "")
    genero = request.args.get("genero", "")
    tipo = request.args.get("tipo", "")

    params = {}
    if titulo:
        params["titulo"] = titulo
    if genero:
        params["genero"] = genero
    if tipo:
        params["tipo"] = tipo

    midias = api_get("/midias/", params=params) or []
    estatisticas = api_get("/estatisticas/") or {}

    # Extract unique genres for the filter dropdown
    all_midias = api_get("/midias/") or []
    generos = sorted(set(m["genero"] for m in all_midias if m.get("genero")))

    return render_template(
        "index.html",
        midias=midias,
        estatisticas=estatisticas,
        generos=generos,
        filters={"titulo": titulo, "genero": genero, "tipo": tipo},
    )


@app.route("/midia/nova", methods=["POST"])
def criar_midia():
    """Create a new media."""
    data = {
        "titulo": request.form.get("titulo"),
        "tipo": request.form.get("tipo"),
        "genero": request.form.get("genero"),
        "ano": int(request.form.get("ano", 2024)),
        "sinopse": request.form.get("sinopse"),
        "capa_url": request.form.get("capa_url") or None,
    }
    resp = api_post("/midias/", json_data=data)
    if resp and resp.status_code == 201:
        flash("Mídia cadastrada com sucesso!", "success")
    else:
        flash("Erro ao cadastrar mídia.", "danger")
    return redirect(url_for("index"))


@app.route("/midia/<int:midia_id>")
def detalhes(midia_id: int):
    """Details page for a specific media."""
    midia = api_get(f"/midias/{midia_id}")
    if not midia:
        flash("Mídia não encontrada.", "danger")
        return redirect(url_for("index"))

    avaliacoes = api_get(f"/avaliacoes/midia/{midia_id}") or []
    usuarios = api_get("/usuarios/") or []

    return render_template(
        "detalhes.html",
        midia=midia,
        avaliacoes=avaliacoes,
        usuarios=usuarios,
    )


@app.route("/midia/<int:midia_id>/avaliar", methods=["POST"])
def avaliar(midia_id: int):
    """Submit a rating for a media."""
    data = {
        "nota": int(request.form.get("nota")),
        "comentario": request.form.get("comentario"),
        "usuario_id": int(request.form.get("usuario_id", DEFAULT_USER_ID)),
        "midia_id": midia_id,
    }
    resp = api_post("/avaliacoes/", json_data=data)
    if resp and resp.status_code == 201:
        flash("Avaliação registrada com sucesso!", "success")
    else:
        flash("Erro ao registrar avaliação.", "danger")
    return redirect(url_for("detalhes", midia_id=midia_id))


@app.route("/listas")
def listas():
    """My lists page."""
    all_listas = api_get("/listas/") or []
    return render_template("listas.html", listas=all_listas)


@app.route("/listas/criar", methods=["POST"])
def criar_lista():
    """Create a new list."""
    data = {
        "nome": request.form.get("nome"),
        "usuario_id": int(request.form.get("usuario_id", DEFAULT_USER_ID)),
    }
    resp = api_post("/listas/", json_data=data)
    if resp and resp.status_code == 201:
        flash("Lista criada com sucesso!", "success")
    else:
        flash("Erro ao criar lista.", "danger")
    return redirect(url_for("listas"))


@app.route("/listas/<int:lista_id>")
def lista_detalhes(lista_id: int):
    """List details page - shows all medias in the list."""
    lista = api_get(f"/listas/{lista_id}")
    if not lista:
        flash("Lista não encontrada.", "danger")
        return redirect(url_for("listas"))

    all_midias = api_get("/midias/") or []
    lista_midia_ids = {m["id"] for m in lista.get("midias", [])}
    available_midias = [m for m in all_midias if m["id"] not in lista_midia_ids]

    return render_template(
        "lista_detalhes.html",
        lista=lista,
        available_midias=available_midias,
    )


@app.route("/listas/<int:lista_id>/midias/adicionar", methods=["POST"])
def adicionar_midia_lista(lista_id: int):
    """Add a media to a list."""
    midia_id = int(request.form.get("midia_id"))
    resp = api_post(f"/listas/{lista_id}/midias", json_data={"midia_id": midia_id})
    if resp and resp.status_code == 201:
        flash("Mídia adicionada à lista!", "success")
    else:
        flash("Erro ao adicionar mídia à lista.", "danger")
    return redirect(url_for("lista_detalhes", lista_id=lista_id))


@app.route("/listas/<int:lista_id>/midias/<int:midia_id>/remover", methods=["POST"])
def remover_midia_lista(lista_id: int, midia_id: int):
    """Remove a media from a list."""
    resp = api_delete(f"/listas/{lista_id}/midias/{midia_id}")
    if resp and resp.status_code == 204:
        flash("Mídia removida da lista!", "success")
    else:
        flash("Erro ao remover mídia da lista.", "danger")
    return redirect(url_for("lista_detalhes", lista_id=lista_id))


@app.route("/listas/<int:lista_id>/deletar", methods=["POST"])
def deletar_lista(lista_id: int):
    """Delete a list."""
    resp = api_delete(f"/listas/{lista_id}")
    if resp and resp.status_code == 204:
        flash("Lista deletada com sucesso!", "success")
    else:
        flash("Erro ao deletar lista.", "danger")
    return redirect(url_for("listas"))


@app.route("/sortear", methods=["GET", "POST"])
def sortear():
    """Sorteador page - random media selection."""
    resultado = None
    erro = None
    tipo = request.form.get("tipo", "") if request.method == "POST" else ""
    genero = request.form.get("genero", "") if request.method == "POST" else ""

    if request.method == "POST":
        params = {}
        if tipo:
            params["tipo"] = tipo
        if genero:
            params["genero"] = genero

        resultado = api_get("/sortear/", params=params)
        if resultado is None:
            erro = "Nenhuma mídia encontrada com os filtros informados."

    all_midias = api_get("/midias/") or []
    generos = sorted(set(m["genero"] for m in all_midias if m.get("genero")))

    return render_template(
        "sortear.html",
        resultado=resultado,
        erro=erro,
        tipo_selecionado=tipo,
        genero_selecionado=genero,
        generos=generos,
    )


@app.route("/estatisticas")
def estatisticas():
    """Statistics page."""
    stats = api_get("/estatisticas/") or {}
    ranking = api_get("/ranking/") or []
    return render_template("estatisticas.html", stats=stats, ranking=ranking)


@app.route("/midia/<int:midia_id>/editar", methods=["POST"])
def editar_midia(midia_id: int):
    """Edit a media."""
    data = {}
    titulo = request.form.get("titulo")
    if titulo:
        data["titulo"] = titulo
    genero = request.form.get("genero")
    if genero:
        data["genero"] = genero
    ano = request.form.get("ano")
    if ano:
        data["ano"] = int(ano)
    sinopse = request.form.get("sinopse")
    if sinopse is not None:
        data["sinopse"] = sinopse
    capa_url = request.form.get("capa_url")
    if capa_url is not None:
        data["capa_url"] = capa_url
    tipo = request.form.get("tipo")
    if tipo:
        data["tipo"] = tipo

    resp = api_put(f"/midias/{midia_id}", json_data=data)
    if resp and resp.status_code == 200:
        flash("Mídia atualizada com sucesso!", "success")
    else:
        flash("Erro ao atualizar mídia.", "danger")
    return redirect(url_for("detalhes", midia_id=midia_id))


@app.route("/midia/<int:midia_id>/deletar", methods=["POST"])
def deletar_midia(midia_id: int):
    """Delete a media."""
    resp = api_delete(f"/midias/{midia_id}")
    if resp and resp.status_code == 204:
        flash("Mídia deletada com sucesso!", "success")
    else:
        flash("Erro ao deletar mídia.", "danger")
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)