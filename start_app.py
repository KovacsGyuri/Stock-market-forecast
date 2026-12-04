"""A helyi alkalmazás indítása Windows alatt a START.bat fájlból."""

import asyncio
import http.client
import importlib
import os
import socket


HOST = "127.0.0.1"
PORT = 8000
URL = f"http://{HOST}:{PORT}/"
STARTUP_TIMEOUT = 30


def port_is_listening():
    try:
        with socket.create_connection((HOST, PORT), timeout=0.5):
            return True
    except OSError:
        return False


def application_is_ready():
    connection = http.client.HTTPConnection(HOST, PORT, timeout=1)
    try:
        connection.request("GET", "/")
        response = connection.getresponse()
        if response.status != 200:
            return False
        page = response.read(64 * 1024)
        return b'id="stockChart"' in page and b'/api/stock/' in page
    except (OSError, http.client.HTTPException):
        return False
    finally:
        connection.close()


def open_browser():
    try:
        os.startfile(URL)
    except OSError:
        print(f"A böngésző nem nyitható meg automatikusan. Nyisd meg ezt a címet: {URL}")
        return False
    return True


def open_running_application():
    if not application_is_ready():
        print(f"Hiba: A {PORT}-es port foglalt. Állítsd le az azt használó programot, majd próbáld újra.")
        return 1
    print(f"A Stock Market Forecast már fut: {URL}")
    return 0 if open_browser() else 1


async def open_when_ready(server):
    clock = asyncio.get_running_loop().time
    deadline = clock() + STARTUP_TIMEOUT
    while not server.should_exit and clock() < deadline:
        if server.started and await asyncio.to_thread(application_is_ready):
            if server.should_exit:
                return False
            print(f"Az alkalmazás elérhető: {URL}")
            await asyncio.to_thread(open_browser)
            return True
        await asyncio.sleep(0.2)

    if not server.should_exit:
        print(f"Hiba: Az alkalmazás főoldala {STARTUP_TIMEOUT} másodpercen belül nem vált elérhetővé.")
        server.should_exit = True
    return False


async def run_server(uvicorn):
    server = uvicorn.Server(uvicorn.Config("main:app", host=HOST, port=PORT))
    readiness = asyncio.create_task(open_when_ready(server))
    try:
        await server.serve()
        return readiness.done() and readiness.result()
    finally:
        readiness.cancel()


def main():
    if port_is_listening():
        return open_running_application()

    try:
        import uvicorn

        for package in ("fastapi", "jinja2", "requests", "yfinance", "numpy", "pandas"):
            importlib.import_module(package)
    except (ImportError, OSError) as error:
        print(f"Hiba: Egy szükséges Python-függőség hiányzik vagy nem tölthető be ({error}).")
        print(r"Telepítés: .venv\Scripts\python.exe -m pip install -r requirements.txt")
        return 1

    print("Az alkalmazás indítása folyamatban. Leállítás: Ctrl+C ebben az ablakban.")
    try:
        if asyncio.run(run_server(uvicorn)):
            print("A szerver leállt.")
            return 0
    except KeyboardInterrupt:
        print("A szerver leállt.")
        return 0
    except SystemExit:
        # Egy másik indítás a portellenőrzés és a szerver indulása között is célba érhet.
        if port_is_listening():
            return open_running_application()
    except Exception as error:
        print(f"Indítási hiba: {error}")

    print("Hiba: A szerver nem indult el. Ellenőrizd az ablakban megjelenő Uvicorn-üzeneteket.")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
