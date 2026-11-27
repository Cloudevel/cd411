#!/usr/bin/env python3
"""Ejecuta los cuadernos de cd411 con nbclient (kernel bash)."""

from __future__ import annotations

import argparse
import os
import shutil
import sys
import tempfile
from pathlib import Path

import nbformat
from nbclient import NotebookClient
from nbclient.exceptions import CellExecutionError

KERNEL = "bash"
TIMEOUT_POR_OMISION = 300
DIRECTORIOS = ("demo", "experimental", "nuevo", "prueba", "lib-ejemplo")
PATRONES = ("ejercicio*",)


def raiz_del_repo() -> Path:
    return Path(__file__).resolve().parents[2]


def configurar_entorno(home: Path) -> None:
    home.mkdir(parents=True, exist_ok=True)
    os.environ["HOME"] = str(home)
    os.environ.setdefault("GIT_PAGER", "cat")
    os.environ.setdefault("GIT_TERMINAL_PROMPT", "0")
    os.environ.setdefault("GIT_EDITOR", "true")
    os.environ.setdefault("LANG", "C.UTF-8")
    os.environ.setdefault("GIT_AUTHOR_NAME", "Ana Ruiz")
    os.environ.setdefault("GIT_AUTHOR_EMAIL", "ana.ruiz@example.com")
    os.environ.setdefault("GIT_COMMITTER_NAME", "Ana Ruiz")
    os.environ.setdefault("GIT_COMMITTER_EMAIL", "ana.ruiz@example.com")
    os.environ.setdefault("XDG_CACHE_HOME", str(home / ".cache"))
    os.environ.setdefault("XDG_CONFIG_HOME", str(home / ".config"))
    # El cuaderno 01 hace `cat ~/.gitconfig` antes de escribir la configuración
    # global. En Codespaces ese archivo suele existir; en el HOME efímero hay
    # que crearlo para que la celda no falle. Los valores coinciden con los
    # que el propio cuaderno asigna después.
    gitconfig = home / ".gitconfig"
    if not gitconfig.exists():
        gitconfig.write_text(
            "[user]\n"
            "\tname = Ana Ruiz\n"
            "\temail = ana.ruiz@example.com\n",
            encoding="utf-8",
        )


def limpiar(raiz: Path) -> None:
    for nombre in DIRECTORIOS:
        ruta = raiz / nombre
        if ruta.is_symlink() or ruta.is_file():
            ruta.unlink()
        elif ruta.is_dir():
            shutil.rmtree(ruta)
    for patron in PATRONES:
        for ruta in raiz.glob(patron):
            if ruta.is_symlink() or ruta.is_file():
                ruta.unlink()
            elif ruta.is_dir():
                shutil.rmtree(ruta)


def listar_cuadernos(raiz: Path) -> list[Path]:
    soluciones = sorted(raiz.glob("soluciones/[0-9][0-9]_*_soluciones.ipynb"))
    alumnos = sorted(raiz.glob("[0-9][0-9]_*.ipynb"))
    if len(soluciones) != 12 or len(alumnos) != 12:
        sys.exit(
            "Se esperaban 12 soluciones y 12 cuadernos de alumno; "
            f"hay {len(soluciones)} y {len(alumnos)}."
        )
    return soluciones + alumnos


def ejecutar(ruta: Path, raiz: Path, timeout: int) -> None:
    cuaderno = nbformat.read(ruta, as_version=4)
    cliente = NotebookClient(
        cuaderno,
        timeout=timeout,
        kernel_name=KERNEL,
        allow_errors=False,
        resources={"metadata": {"path": str(raiz)}},
    )
    cliente.execute()


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Ejecuta las soluciones 00–11 y luego los cuadernos de alumno."
    )
    parser.add_argument(
        "--timeout",
        type=int,
        default=TIMEOUT_POR_OMISION,
        help="Segundos de espera por cuaderno (por omisión, 300).",
    )
    args = parser.parse_args()

    raiz = raiz_del_repo()
    os.chdir(raiz)

    cuadernos = listar_cuadernos(raiz)
    fallas: list[str] = []

    with tempfile.TemporaryDirectory(prefix="cd411-home-") as tmp:
        configurar_entorno(Path(tmp))
        for ruta in cuadernos:
            relativa = ruta.relative_to(raiz)
            limpiar(raiz)
            try:
                ejecutar(ruta, raiz, args.timeout)
            except CellExecutionError as exc:
                print(f"[FALLA] {relativa}\n{exc}", flush=True)
                fallas.append(str(relativa))
            except Exception as exc:  # noqa: BLE001
                print(f"[FALLA] {relativa}\n{exc}", flush=True)
                fallas.append(str(relativa))
            else:
                print(f"[OK] {relativa}", flush=True)
        limpiar(raiz)

    if fallas:
        print("\n[CUADERNOS] Fallaron:", *fallas, sep="\n  - ")
        return 1
    print(f"\n[CUADERNOS] {len(cuadernos)} cuadernos en verde.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
